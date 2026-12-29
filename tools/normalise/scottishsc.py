"""Parse a Scottish Sentencing Council guideline PDF into a Provision. No file writing here.

Text is rebuilt from each text fragment's position on the page (pypdf's visitor), because plain
text extraction loses which column of a table a cell belongs to (and `pdftotext -layout` shifts
table rows). Rules, for the causing-death-by-driving guideline (checked December 2026):

* Running header (top of page, y > 760) and page number (y < 40) are dropped.
* Small tables (one cell per column, or the sentencing range grid) are rebuilt as Markdown tables
  by assigning each fragment to its nearest column header and, in the grid, its nearest row label.
* The large factor tables (seriousness features, aggravating and mitigating factors) cannot be
  attributed to columns safely, so they are NOT reproduced: a marker names the PDF page, and the
  unit is flagged for review.
* The parse fails loudly if the numbered paragraphs 1 to 40 are not all found in order, or if the
  table anchors move, so a changed PDF is never half-read.
"""
import io
import re

from pypdf import PdfReader

from tools.fetch import scottishsc
from tools.normalise.clml import Provision
from tools.normalise.extent import resolve

TOP, BOTTOM = 760, 40
LINE_TOL = 2.5

# Pages whose big factor tables are omitted: page -> what the table is. The table starts at the
# header fragment and runs to the bottom of the page.
OMIT = {
    5: ("SERIOUSNESS", "Step 1 seriousness features (levels A, B and C) for s.1"),
    7: ("AGGRAVATING", "Step 3 aggravating and mitigating factors for s.1"),
    12: ("AGGRAVATING", "Step 3 aggravating and mitigating factors for s.3A"),
    16: ("AGGRAVATING", "Step 3 aggravating and mitigating factors for s.2B"),
    20: ("AGGRAVATING", "Step 3 aggravating and mitigating factors for ss.3ZB and 3ZC"),
}
# Small tables rebuilt from positions: page -> list of (start text, end text or None for 'to the
# bottom margin', column header texts, row label texts or None for a single row).
TABLES = {
    6: [("LEVEL", r"\d{1,2}\. ", ["RANGE"], ["A", "B", "C"])],
    9: [("STANDARD OF DRIVING", None, ["LEVEL A", "LEVEL B", "LEVEL C"], None)],
    10: [("LEVEL OF INTOXICATION", "Step 2", ["LEVEL 1", "LEVEL 2", "LEVEL 3"], None),
         ("STANDARD OF DRIVING", None, ["LEVEL A", "LEVEL B", "LEVEL C"], ["LEVEL 1", "LEVEL 2", "LEVEL 3"])],
    14: [("SERIOUSNESS", None, ["LEVEL A", "LEVEL B", "LEVEL C"], None)],
    15: [("LEVEL", r"\d{1,2}\. ", ["RANGE"], ["A", "B", "C"])],
    18: [("SERIOUSNESS", "Step 2", ["LEVEL A", "LEVEL B"], None),
         ("LEVEL", None, ["RANGE"], ["A", "B"])],
}
PARA = re.compile(r"^(\d{1,2})\. ")
EXPECTED_PARAS = list(range(1, 41))


class Frag:
    __slots__ = ("x", "y", "text", "size")

    def __init__(self, x, y, text, size):
        self.x, self.y, self.text, self.size = x, y, text, size


def page_fragments(reader: PdfReader, n: int) -> list[Frag]:
    out: list[Frag] = []

    def visit(text, cm, tm, font_dict, font_size):
        if text and text.strip():
            out.append(Frag(tm[4], tm[5], re.sub(r"\s+", " ", text).strip(), font_size * abs(tm[3])))

    reader.pages[n - 1].extract_text(visitor_text=visit)
    return [f for f in out if BOTTOM < f.y < TOP]


def group_lines(frags: list[Frag]) -> list[list[Frag]]:
    """Lines top to bottom, fragments left to right. A superscript footnote marker (small digit
    inside a line of text) is attached to the line it belongs to, as '[1]', not made a line of its own."""
    sups = [f for f in frags if f.size < 9 and f.text.isdigit() and f.x > 45]
    frags = [f for f in frags if f not in sups]
    lines: list[list[Frag]] = []
    for f in sorted(frags, key=lambda f: (-f.y, f.x)):
        if lines and abs(lines[-1][0].y - f.y) <= LINE_TOL:
            lines[-1].append(f)
        else:
            lines.append([f])
    for sup in sups:
        below = [l for l in lines if -2 <= sup.y - l[0].y <= 8]
        if below:
            min(below, key=lambda l: abs(sup.y - l[0].y)).append(Frag(sup.x, sup.y, f"[{sup.text}]", sup.size))
        else:
            lines.append([Frag(sup.x, sup.y, f"[{sup.text}]", sup.size)])
    lines.sort(key=lambda l: -l[0].y)
    return [sorted(l, key=lambda f: f.x) for l in lines]


def _find(frags: list[Frag], text: str) -> Frag:
    found = [f for f in frags if f.text == text] or [f for f in frags if f.text.startswith(text)]
    if not found:
        raise ValueError(f"anchor {text!r} not found: PDF layout changed")
    return max(found, key=lambda f: f.y)


def build_table(frags: list[Frag], headers: list[str], rows: list[str] | None) -> str:
    """Markdown table from fragments (already limited to the table region, headers included)."""
    cols = []
    for h in headers:
        hf = [f for f in frags if f.text == h]
        if not hf:
            raise ValueError(f"table header {h!r} not found: PDF layout changed")
        cols.append(max(hf, key=lambda f: f.y))
    head_y = max(c.y for c in cols)
    body = [f for f in frags if f.y < head_y - 3 and f not in cols]
    row_labels: list[Frag] = []
    if rows:
        for r in rows:
            cands = [f for f in body if f.text == r and f.x < min(c.x for c in cols)]
            if not cands:
                raise ValueError(f"row label {r!r} not found: PDF layout changed")
            row_labels.append(cands[0])
        left = max(l.x for l in row_labels) + 30
        body = [f for f in body if f.x > left and f not in row_labels]  # drop the row-label column
    cells: dict[tuple[int, int], list[Frag]] = {}
    for f in body:
        c = min(range(len(cols)), key=lambda i: abs(f.x - cols[i].x))
        r = min(range(len(row_labels)), key=lambda i: abs(f.y - (row_labels[i].y + (8 if len(cols) > 1 else 0)))) if row_labels else 0
        cells.setdefault((r, c), []).append(f)
    nrows = len(row_labels) or 1
    lines = ["| " + (" | " if rows else "") + " | ".join(h.title() for h in headers) + " |",
             "|" + " --- |" * (len(headers) + (1 if rows else 0))]
    for r in range(nrows):
        texts = []
        for c in range(len(cols)):
            fs = sorted(cells.get((r, c), []), key=lambda f: (-f.y, f.x))
            texts.append(re.sub(r"\s+", " ", " ".join(f.text for f in fs)).strip().replace("|", "\\|"))
        if not any(texts):
            raise ValueError(f"empty table row {r}: PDF layout changed")
        lines.append("| " + (f"{rows[r].title()} | " if rows else "") + " | ".join(texts) + " |")
    return "\n".join(lines)


def applicability_table(frags: list[Frag]) -> tuple[float, str, set[int]]:
    """Page 2: which sections of the Act the guideline covers, and on which pages (3 columns)."""
    head = _find(frags, "SECTION")  # the header is three lines: SECTION / OF THE / ACT
    last_header = _find(frags, "ACT")
    region = [f for f in frags if f.y < last_header.y - 3]
    labels = sorted((f for f in region if f.x < 110), key=lambda f: -f.y)
    if [l.text for l in labels] != ["1", "3A", "2B", "3ZB and 3ZC"]:
        raise ValueError(f"applicability table rows {[l.text for l in labels]}: PDF layout changed")
    rows = []
    for lab in labels:
        mine = [f for f in region if f.x >= 110 and min(labels, key=lambda l: abs(l.y - f.y)) is lab]
        offence = " ".join(f.text for f in sorted((f for f in mine if f.x < 450), key=lambda f: (-f.y, f.x)))
        pages = " ".join(f.text for f in mine if f.x >= 450)
        rows.append(f"| {lab.text} | {offence} | {pages} |")
    table = "| Section of the Act | Offence | Pages |\n| --- | --- | --- |\n" + "\n".join(rows)
    return head.y + 14, table, {id(f) for f in frags if f.y <= head.y + 6}


def render_page(reader: PdfReader, n: int, omitted: list[str]) -> list[str]:
    frags = page_fragments(reader, n)
    blocks: list[tuple[float, str]] = []  # (y of block, text); sorted top to bottom
    consumed: set[int] = set()
    if n == 2:
        y, table, used = applicability_table(frags)
        consumed |= used
        blocks.append((y, table))
    if n in OMIT:
        anchor, what = OMIT[n]
        top = _find(frags, anchor).y + 14
        region = [f for f in frags if f.y <= top]
        consumed |= {id(f) for f in region}
        blocks.append((top, f"> [Table not reproduced: {what}. Its columns cannot be read reliably from the PDF text. See page {n} of the PDF.]"))
        omitted.append(f"page {n}: {what}")
    for start, end, headers, rows in TABLES.get(n, []):
        y_top = _find(frags, start).y + 6
        if end:
            below = [f for f in frags if f.y < y_top - 10 and re.match(end, f.text)]
            if not below:
                raise ValueError(f"table end {end!r} not found on page {n}: PDF layout changed")
            y_bottom = max(f.y for f in below) + 6
        else:
            y_bottom = BOTTOM
        # the grid on page 10 ends above the footnote at the foot of the page
        if n == 10 and end is None:
            y_bottom = 100
        region = [f for f in frags if y_bottom < f.y <= y_top and id(f) not in consumed]
        consumed |= {id(f) for f in region}
        title = _find(region, start).text
        label = title.capitalize()
        if headers == ["RANGE"]:
            label = "Sentencing range"
        elif rows:
            label = "Sentencing range by level of intoxication (rows) and standard of driving (columns)"
        table = build_table([f for f in region if f.text != start], headers, rows)
        if headers == ["RANGE"]:
            table = table.replace("|  | Range |", "| Seriousness level | Range |", 1)
        blocks.append((y_top, f"**{label}**\n\n" + table))
    rest = [f for f in frags if id(f) not in consumed]
    para: list[str] = []
    size = 0.0

    def flush():
        nonlocal para
        if para:
            text = " ".join(para).strip()
            blocks.append((flush.y, ("## " if size >= 14 else "### " if text.startswith("Step ") else "") + text))
        para = []

    flush.y = 0.0
    for line in group_lines(rest):
        text = " ".join(f.text for f in line)
        size_here = max(f.size for f in line)
        starts_block = bool(PARA.match(text)) or text.startswith("Step ") or size_here >= 14 or text[:1].isdigit() and size_here < 9
        heading_continues = bool(para) and size >= 14 and size_here >= 14  # a heading wrapped onto two lines
        if not heading_continues and (starts_block or (para and size_here != size and (size_here >= 14 or size >= 14))):
            flush()
            flush.y = line[0].y
            size = size_here
        elif not para:
            flush.y = line[0].y
            size = size_here
        para.append(text)
    flush()
    blocks.sort(key=lambda b: -b[0])
    return [b[1] for b in blocks]


def parse(raw: bytes, uri: str, known: set[str] | None = None, file_version: str = "") -> Provision:
    reader = PdfReader(io.BytesIO(raw))
    if len(reader.pages) != 22:
        raise ValueError(f"expected 22 pages, found {len(reader.pages)}: the guideline has been replaced; review before parsing")
    omitted: list[str] = []
    out: list[str] = []
    for n in range(2, len(reader.pages)):  # page 1 is the cover (title, date); the last page is the back cover
        out.extend(render_page(reader, n, omitted))
    text = "\n\n".join(b for b in out if b.strip())
    paras = [int(m.group(1)) for m in re.finditer(r"(?m)^(\d{1,2})\. ", text)]
    if paras != EXPECTED_PARAS:
        raise ValueError(f"numbered paragraphs found {paras}: PDF layout changed")
    version = scottishsc.version_date(raw) or file_version
    cites = {f"ukpga/1988/52/section/{s}" for s in ("1", "2B", "3A", "3ZB", "3ZC")}
    if known is not None:
        cites &= known
    where = resolve(uri, text)
    review = list(where.review) + [
        "PDF text rebuilt from positions: check every table against the PDF",
        f"{len(omitted)} factor tables not reproduced: " + "; ".join(omitted),
    ]
    return Provision(
        id=uri,
        title="Scottish Sentencing Council guideline: " + scottishsc.GUIDELINES[uri][1],
        level="guideline",
        parent=None,
        extent=where.extent,
        valid_from=version,
        status="in-force",
        unapplied_changes=0,
        cites=sorted(cites),
        snapshot=version,
        text=text,
        review=review,
        # A Scottish court must have regard to an applicable guideline and state its reasons if it
        # does not follow it (guideline paragraphs 3 and 4).
        binding="binding",
        extent_basis=where.basis,
        extent_evidence=where.evidence,
    )
