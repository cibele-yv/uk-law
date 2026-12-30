"""HTTP access to the Scottish Sentencing Council's guideline PDFs. Knows nothing about areas or storage.

Unit IDs are 'scottish-sentencing/guidelines/<name>'; GUIDELINES maps each to its PDF.

Licence, read at https://www.scottishsentencingcouncil.org.uk/crown-copyright/ on 2026-12-29: "You may use
and re-use the information featured on this website (excluding logos and photographs) free of charge in
any format or medium, under the terms of the Open Government Licence." robots.txt allows /media/.
"""
import io
import re
import time
from datetime import datetime

import httpx
from pypdf import PdfReader

from tools.fetch.legislation import Fetched, user_agent

PREFIX = "scottish-sentencing"
EXT = ".pdf"
DELAY = 2
BASE = "https://www.scottishsentencingcouncil.org.uk"
SOURCE = {
    "publisher": "Scottish Sentencing Council (Crown copyright)",
    "format": "PDF",
    "licence": "OGL",  # the site links "the Open Government Licence" without a version
}
GUIDELINES = {
    "scottish-sentencing/guidelines/statutory-offences-of-causing-death-by-driving": (
        "/media/ytuhsy0m/statutory-offences-of-causing-death-by-driving-sentencing-guideline.pdf",
        "Statutory offences of causing death by driving",
    ),
}


def handles(uri: str) -> bool:
    return uri.split("/")[0] == PREFIX


def pdf_url(uri: str) -> str:
    return BASE + GUIDELINES[uri][0]


def page_texts(content: bytes) -> list[str]:
    return [(p.extract_text() or "") for p in PdfReader(io.BytesIO(content)).pages]


def canonical(content: bytes) -> bytes:
    """Compare PDFs on their text only: re-saving a PDF changes its bytes, not its words."""
    return re.sub(r"\s+", " ", " ".join(page_texts(content))).strip().encode("utf-8")


def version_date(content: bytes) -> str | None:
    """'Effective from 16 January 2024' on the cover page."""
    first = page_texts(content)[0]
    m = re.search(r"Effective from\s+(\d{1,2})\s+(\w+)\s+(\d{4})", first)
    if not m:
        return None
    try:
        return datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%d %B %Y").strftime("%Y-%m-%d")
    except ValueError:
        return None


class ScottishSentencingClient:
    def __init__(self) -> None:
        self._http = httpx.Client(headers={"User-Agent": user_agent()}, timeout=90, follow_redirects=True)
        self._last = 0.0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._http.close()

    def _wait(self) -> None:
        pause = self._last + DELAY - time.monotonic()
        if pause > 0:
            time.sleep(pause)
        self._last = time.monotonic()

    def get(self, uri: str) -> Fetched:
        """Fetch one guideline PDF; retry once on network errors. Never raises."""
        url = pdf_url(uri)
        res = Fetched(uri, url)
        for _ in (1, 2):
            self._wait()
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
            if not res.content.startswith(b"%PDF"):
                res.error = "not a PDF: the link has moved"
                return res
            try:
                res.version = version_date(res.content)
            except Exception as e:  # a damaged PDF
                res.error = f"cannot read PDF: {type(e).__name__}: {e}"
                return res
            res.title = GUIDELINES[uri][1]
            if not res.version:
                res.error = "no 'Effective from' date on the cover page: layout changed"
        return res
