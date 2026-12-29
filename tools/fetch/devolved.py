"""HTTP access to the plain-English pages of the Northern Ireland and Scottish governments
and courts. Knows nothing about areas or storage.

Unit IDs are '<site>/<page path>':
  nidirect/articles/fixed-penalties-motoring-offences          www.nidirect.gov.uk
  scotcourts/taking-action/paying-a-fine/police-scotland-fixed-penalty-notices
                                                               www.scotcourts.gov.uk
  mygovscot/police-fiscal-warning-penalty                      www.mygov.scot

Licences, read at the source on 2026-11-21 (docs/SPIKE-scotland-ni-sentencing.md): each site
allows reuse under the Open Government Licence, excluding logos (and, for the Scottish Courts,
photographs). mygov.scot says "most" of its content, so third-party material flagged on a page
is not used. Pages are guidance, never law.
"""
import re
import time
from datetime import datetime, timezone

import httpx
from lxml import html

from tools.fetch.legislation import Fetched, user_agent

EXT = ".html"
SOURCE = {"format": "HTML", "licence": "OGL"}  # the sites link "the Open Government Licence" without a version
SITES = {
    "nidirect": {
        "base": "https://www.nidirect.gov.uk/",
        "publisher": "nidirect, Northern Ireland Executive (Crown copyright)",
        "content": "//article[@id='main-article']",
        "title": "//article[@id='main-article']//h1",
        "date_meta": ["article:modified_time", "og:updated_time"],
        "delay": 10,  # robots.txt: Crawl-delay 10
        "trailing_slash": False,
    },
    "scotcourts": {
        "base": "https://www.scotcourts.gov.uk/",
        "publisher": "Scottish Courts and Tribunals Service (Crown copyright)",
        "content": "//main//div[contains(@class,'subContent')]",
        "title": "//main//section[contains(@class,'headerBanner')]//h1",
        "date_meta": [],  # the page shows no date: the retrieval date is used and the unit flagged
        "delay": 2,
        "trailing_slash": True,
    },
    "mygovscot": {
        "base": "https://www.mygov.scot/",
        "publisher": "mygov.scot, Scottish Government (Crown copyright)",
        "content": "//main[@id='main-content']",
        "title": "//main[@id='main-content']//h1",
        "date_meta": ["dc.date.modified"],
        "delay": 2,
        "trailing_slash": False,
    },
}


def handles(uri: str) -> bool:
    return uri.split("/")[0] in SITES


def site_of(uri: str) -> dict:
    return SITES[uri.split("/")[0]]


def publisher(uri: str) -> str:
    return site_of(uri)["publisher"]


def page_url(uri: str) -> str:
    site, path = uri.split("/", 1)
    return SITES[site]["base"] + path + ("/" if SITES[site]["trailing_slash"] else "")


def content_element(content: bytes, uri: str):
    """The page's own text container (not navigation, search box or footer), or None."""
    found = html.fromstring(content).xpath(site_of(uri)["content"])
    return found[0] if found else None


def page_title(content: bytes, uri: str) -> str | None:
    found = html.fromstring(content).xpath(site_of(uri)["title"])
    return re.sub(r"\s+", " ", found[0].text_content()).strip() if found else None


def canonical_for(uri: str):
    def canonical(content: bytes) -> bytes:
        """Compare pages on the visible text of the content element only: the rest of the
        page (navigation, tokens, scripts) changes on every request."""
        el = content_element(content, uri)
        if el is None:
            return content
        for e in el.xpath(".//script|.//style|.//form|.//input|.//nav"):
            e.drop_tree()
        return re.sub(r"\s+", " ", el.text_content()).strip().encode("utf-8")
    return canonical


def version_date(content: bytes, uri: str) -> str | None:
    """The page's own modified date (a <meta> tag), as YYYY-MM-DD, or None."""
    doc = html.fromstring(content)
    for name in site_of(uri)["date_meta"]:
        for m in doc.xpath("//meta[@property=$n or @name=$n]", n=name):
            found = re.match(r"(\d{4}-\d{2}-\d{2})", m.get("content") or "")
            if found:
                return found.group(1)
    return None


class DevolvedClient:
    def __init__(self) -> None:
        self._http = httpx.Client(headers={"User-Agent": user_agent()}, timeout=60, follow_redirects=True)
        self._last: dict[str, float] = {}

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._http.close()

    def _wait(self, site: str) -> None:
        pause = self._last.get(site, 0.0) + SITES[site]["delay"] - time.monotonic()
        if pause > 0:
            time.sleep(pause)
        self._last[site] = time.monotonic()

    def get(self, uri: str) -> Fetched:
        """Fetch one page; retry once on network errors. Never raises."""
        url = page_url(uri)
        res = Fetched(uri, url)
        for _ in (1, 2):
            self._wait(uri.split("/")[0])
            try:
                r = self._http.get(url)
            except httpx.HTTPError as e:
                res.error = f"{type(e).__name__}: {e}"
                continue
            res.error, res.status, res.content = None, r.status_code, r.content
            break
        if res.status is not None and res.status != 200:
            res.error = f"HTTP {res.status}"
        elif res.ok:
            el = content_element(res.content, uri)
            if el is None:
                res.error = "content element not found: page layout changed"
                return res
            res.title = page_title(res.content, uri)
            if not res.title:
                res.error = "no title (h1): page layout changed"
                return res
            # A page with no date gets the day we retrieved it; the normaliser flags it for review.
            res.version = version_date(res.content, uri) or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        return res
