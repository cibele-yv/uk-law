"""Parse one raw nidirect / Scottish Courts / mygov.scot page into a Provision. No file writing here.

These are plain-English pages, so they are `guidance` and `binding: guidance`, like GOV.UK pages:
they explain the answer and never replace the legislation. Their territory is recorded in
curation/extent.yaml (NI for nidirect, Scotland for the other two), with the page's own words.
"""
import copy
from datetime import date

from lxml import html

from tools.fetch import devolved
from tools.normalise.clml import Provision
from tools.normalise.extent import resolve
from tools.normalise.htmlmd import Markdown, clean


def parse(raw: bytes, uri: str, known: set[str] | None = None, file_version: str = "") -> Provision:
    el = devolved.content_element(raw, uri)
    if el is None:
        raise ValueError("content element not found: page layout changed")
    el = copy.deepcopy(el)
    for e in el.xpath(".//script|.//style|.//form|.//nav|.//svg|.//input|.//label|.//noscript|.//*[contains(@class,'print')]"):
        e.drop_tree()
    title = devolved.page_title(raw, uri)
    if not title:
        raise ValueError("no title (h1): page layout changed")
    for h in el.xpath(".//h1"):
        h.drop_tree()

    md = Markdown()
    text = md.render(html.tostring(el, encoding="unicode")).strip()
    if len(text) < 200:
        raise ValueError(f"only {len(text)} characters of text: page layout changed")

    where = resolve(uri, text)
    review = list(where.review)
    if md.unhandled:
        review.append(f"unhandled HTML elements: {', '.join(sorted(md.unhandled))}")
    version = devolved.version_date(raw, uri)
    if not version:
        version = file_version  # the date we retrieved the page
        review.append("page shows no date: version date is the date it was retrieved")
    elif int(version[:4]) < date.today().year - 3:
        review.append(f"page last updated {version}: check it is still current")
    if "<table" in html.tostring(el, encoding="unicode"):
        review.append("table")
    return Provision(
        id=uri,
        title=f"{devolved.publisher(uri).split(',')[0]}: {title}",
        level="guidance",
        parent=None,
        extent=where.extent,
        valid_from=version,
        status="in-force",
        unapplied_changes=0,
        cites=[],
        snapshot=version,
        text=text,
        review=review,
        binding="guidance",
        extent_basis=where.basis,
        extent_evidence=where.evidence,
    )
