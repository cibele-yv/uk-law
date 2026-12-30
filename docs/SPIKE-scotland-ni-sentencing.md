# Spike: sentencing and fine sources for Scotland and Northern Ireland

Question: is there an official, fetchable source for "what is the usual fine" in Scotland and Northern Ireland, like the Sentencing Council guidelines the knowledge base holds for England and Wales? Research only: nothing was built. Done 2026-11-20 from web search results (search result text, not full page reads) plus a check of what `data/` already holds. Items marked **unconfirmed** were not read at source and must be checked before anything is built on them.

## Findings

| | Scotland | Northern Ireland |
|---|---|---|
| Sentencing guideline body | Scottish Sentencing Council (statutory, guidelines approved by the High Court of Justiciary) | No equivalent body found. Guidance is Court of Appeal and Crown Court decisions published on judiciaryni.uk (case law, level 5 in our scheme) |
| Road traffic guidelines published | **Statutory offences of causing death by driving**, in force 16 January 2024 (High Court approved 31 October 2023). Principles and purposes of sentencing, effective 26 November 2018 (from a secondary footnote: **unconfirmed**) | None found as a formal guideline. The Lady Chief Justice's Sentencing Group section exists on judiciaryni.uk but what it holds on road traffic is **unconfirmed** |
| Speeding, no insurance, mobile phone, drink drive (the common questions) | **No Scottish guideline found.** The Council's speeding page is an educational "If you were the judge" case study, not a guideline | Nothing found |
| Plain-English fixed penalty amounts | mygov.scot, safetycameras.gov.scot, Scottish Courts and Tribunals Service: £100 and 3 points for speeding. Sources disagree on the payment period for a police fixed penalty notice (21 days on mygov.scot, 28 days on scotcourts.gov.uk): check the notice | nidirect.gov.uk and justice-ni.gov.uk. **Different from Great Britain:** nidirect describes a £60 conditional offer with 3 points for camera-detected speeding, and fixed penalties of £60 to £200 for endorsable offences; careless driving is £100 and 3 points. All **unconfirmed** at source |
| Reuse licence | Scotland.gov.uk, mygov.scot and Scottish Sentencing Council licences **not checked** | nidirect says its content, except logos, can be reused under the Open Government Licence (confirmed from search result text; read the page before fetching) |
| Statutory maximums (standard scale) | Not in `data/`: no Scottish standard scale or Scottish offence maxima | The NI Order tables of penalties are partly held; the NI fixed penalty amounts are set by an Order that is **not** in `data/` |

## What is already in the knowledge base
- Scotland: 15 units (Criminal Procedure (Scotland) Act 1995 ss.77, 136, 136B, 176, 211-215, 219, 226A, 226C; SSI 2014/328 regs 2-3; SSI 2019/83 reg 2, new in this branch).
- Northern Ireland: 67 units from its own Orders (72 after option 4, below). `nisi/1996/1320/article/59` says the fixed penalty is "such amount as the Department may by order prescribe" or half the maximum fine; the Order that prescribes it was not held when this spike was written; it is now (see Update).

## Why it matters
Nothing in Scotland or Northern Ireland should be answered with the England and Wales figure. The NI speeding conditional offer is reported as £60, not £100, so applying GB amounts to NI would be wrong. The partial-coverage warning and `answer_check` already tell the model to say the usual fine cannot be given; this spike says whether that can change.

## Options, ranked

| # | Option | Gain | Cost | Risk |
|---|---|---|---|---|
| 1 | **Fetch the Scottish death-by-driving guideline** (Scottish Sentencing Council PDF, effective 16 January 2024) | Binding guidance for the most serious driving offences. Covers sections 1, 2B, 3ZB, 3ZC, 3A | Medium. A new publisher, PDF parsing (the fetchers cover legislation.gov.uk, GOV.UK and the Sentencing Council only), licence check | Low legal risk, but serious offences are rare questions |
| 2 | **Fetch NI plain-English pages from nidirect** (fixed penalties for motoring offences; speed limits and penalties) as `guidance` level | Answers "what is the fixed penalty" for NI, the most common question | Low to medium. Same shape as the GOV.UK fetcher; read the Crown copyright page first | Medium: amounts change by Order. Needs `extent: [NI]` recorded and a review flag like GOV.UK |
| 3 | **Fetch the Scottish equivalents** (mygov.scot speeding and fixed penalty pages) | The same for Scotland | Low to medium after #2 | Licence of mygov.scot **unchecked**. The 21 vs 28 day conflict must be preserved, not smoothed over |
| 4 | **Fetch the NI order that prescribes fixed penalty amounts and the Scottish standard scale of fines** from legislation.gov.uk | The legal basis for the amounts | Low. The existing legislation fetcher works | Low |
| 5 | NI Court of Appeal sentencing decisions (judiciaryni.uk) | Real sentencing practice | High. Case law, level 5, which does not exist yet | High. Not binding as a tariff in the way a guideline is |

## Recommendation
Do #4 first (cheap, uses the existing fetcher, gives the legal basis), then #2 and #3 as guidance units with their licences confirmed, then #1. Leave #5 until case law (level 5) is built. None of these gives "the usual fine" the way the Sentencing Council's Band tables do for England and Wales, so even after all of them the partial-coverage warning should stay: Scotland and Northern Ireland would still lack court sentencing guidance for the common offences.

## To do before building (not done here)
1. Open each candidate page and read its licence statement (scottishsentencingcouncil.org.uk, mygov.scot, nidirect.gov.uk, justice-ni.gov.uk).
2. Identify the NI Order prescribing motoring fixed penalty amounts and the current standard scale references in Scotland and Northern Ireland, on legislation.gov.uk.
3. Confirm the £60 and £100 NI figures against nidirect and the Order itself.
4. Check the Scottish Sentencing Council guideline list for anything newer than the death-by-driving guideline.

## Sources used
- Scottish Sentencing Council: https://www.scottishsentencingcouncil.org.uk/news-and-media/news/the-councils-death-by-driving-guideline-is-now-in-force , https://scottishsentencingcouncil.org.uk/sentencing-guidelines/approved-guidelines , https://www.scottishsentencingcouncil.org.uk/gillian-speeding/
- Northern Ireland Judicial Office: https://www.judiciaryni.uk/judiciary-decision-types/type/road-traffic-offences-47
- nidirect: https://nidirect.gov.uk/articles/fixed-penalties-motoring-offences , https://www.nidirect.gov.uk/articles/speed-limits-and-penalties-breaking-them , https://nidirect.gov.uk/content/crown-copyright
- Scotland: https://www.mygov.scot/parking-bus-lane-fine/fixed-penalty-notice , https://scotcourts.gov.uk/taking-action/paying-a-fine/police-scotland-fixed-penalty-notices/
- legislation.gov.uk: https://www.legislation.gov.uk/ssi/2019/83/made , https://www.legislation.gov.uk/uksi/1993/176/data.htm

## Update: option 4 done (2026-11-21)

Added from legislation.gov.uk with the existing fetcher (6 units, test questions rt-035 to rt-038):
- `nisr/2007/319` article 2 and Schedule 1: the Road Traffic (Fixed Penalty) Order (Northern Ireland) 2007, as amended (text as at 2023-05-15, no unapplied changes). **The NI £60 and £100 figures are confirmed in law:** item 54 "Any other fixed penalty offence involving obligatory endorsement | £60"; item 25A (Article 12 of the 1995 Order, careless driving) "£100".
- `nisr/1997/369` article 2 and Schedule 1: the Road Traffic (Fixed Penalty) (Offences) Order (Northern Ireland) 1997 (as made, 1997-08-14), which lists "Article 43 ... Contravening speed limit" as a fixed penalty offence. Together with item 54 this makes £60 the NI speeding fixed penalty. The 1997 text is as made: amendments are not shown.
- `nisi/1984/703` article 5: the NI standard scale (level 3 £1,000). It has 2 unapplied changes.
- `ukpga/1995/46` section 225: the Scottish standard scale (level 3 £1,000).

Still open: the nidirect and mygov.scot pages (options 2 and 3), the Scottish death-by-driving guideline (option 1), and the GB-wide fixed penalty Order is `uksi/2000/2792` (already held). The Schedule 2 graduated fixed penalties (drivers' hours, goods vehicles) of the 2007 Order were not fetched. The partial-coverage warning stays: neither nation has court sentencing guidance for the common offences.


## Licences checked at source (2026-11-21)

Each licence page was read directly (not from search snippets). All three allow reuse under the Open Government Licence, excluding logos. Nothing has been fetched yet.

| Site | Page read | What it says | Notes |
|---|---|---|---|
| nidirect | https://www.nidirect.gov.uk/articles/crown-copyright | "You may use and re-use the information featured on this website (not including logos) free of charge in any format or medium, under the terms of the Open Government Licence" | Conditions: acknowledge the source and link to the licence where possible; do not suggest official status or endorsement; do not mislead. Exempt: personal data, third-party rights, logos, and Ordnance Survey of Northern Ireland (OSNI) / Land & Property Services mapping. The page cites the Data Protection Act 1998, so its wording is dated |
| mygov.scot | https://www.mygov.scot/about-mygovscot ("Last updated 2 Sept 2025") | "Most of the content on mygov.scot (except for logos) is covered by Crown Copyrights and can be reused, free of charge under the terms of the Open Government Licence" | "Most", so each page is to be checked, and re-used third-party content (for example from the Information Commissioner) is flagged on its own page. `https://www.mygov.scot/copyright` is general advice on copyright for businesses and is not the site licence |
| Scottish Courts and Tribunals Service | https://www.scotcourts.gov.uk/meta/crown-copyright | "You may use and re-use the information featured on this website (excluding logos and photographs) free of charge in any format or medium, under the terms of the Open Government Licence" | Third-party material is not covered. Court recordings are a separate matter and are not to be reused |

The OGL needs attribution, so each fetched unit must record the publisher, URL and licence (the schema already has `source.licence`), and the answer cites the URL. Add the OGL version (the pages link only to "the Open Government Licence" without a version) when the fetcher is written, after reading what each page links to.

Pages to fetch (not yet read for content): nidirect `articles/fixed-penalties-motoring-offences` and `articles/speed-limits-and-penalties-breaking-them`; mygov.scot `parking-bus-lane-fine/fixed-penalty-notice` is a parking page and is probably the wrong one, so find the speeding and motoring fixed penalty page; scotcourts `taking-action/paying-a-fine/police-scotland-fixed-penalty-notices/`. The 21 vs 28 day conflict must be kept as written.


## Content pages read (2026-11-27)

Read directly from the four pages; nothing fetched into `data/` yet.

**nidirect** (`articles/fixed-penalties-motoring-offences`, `articles/speed-limits-and-penalties-breaking-them`; neither page shows a date)
- Non-endorsable fixed penalty: £30, pay within 21 days. Endorsable (e.g. speeding or no insurance caught by an officer): "between £60 and £200", 21 days, licence handed in within 7 days. Conditional offer (e.g. speeding on camera): £60, 28 days, licence sent with payment.
- Speeding conditional offer: "£60.00 and three penalty points", plus an offender levy of £5.00 for people aged 18 and over (so £65). Not offered with nine or more valid points or if the speed is over the limit for the offer. Speed awareness course instead of points, once in three years, within set speed bands.
- **These agree with the law now held:** Schedule 1 of the 2007 Order item 54 (£60 for any other endorsable fixed penalty offence) and item 55 (£30 for any other fixed penalty offence). The £5 levy and the 28-day conditional offer period are not in any unit held, so they rest on this page alone (guidance, not law).

**Scotland**
- Scottish Courts (`taking-action/paying-a-fine/police-scotland-fixed-penalty-notices/`): police fixed penalty notices for antisocial behaviour or road traffic offences: "you have 28 days to make payment in full or request a court hearing"; if neither, "the fine will be increased by 50% and registered for enforcement".
- mygov.scot `police-fiscal-warning-penalty` (last updated 4 May 2018): police fixed penalty notices are on-the-spot fines for minor offences; "if you do not pay most fines within 28 days, they'll go up in value"; a court hearing can be requested within 28 days.
- mygov.scot `parking-bus-lane-fine/fixed-penalty-notice` (last updated 7 Apr 2026): "You have 21 days to pay an FPN", but this page is only about **parking and bus lane** notices.

**Corrections to the spike's findings above**
1. **The 21 vs 28 day "conflict" is not a conflict between the two sites.** mygov.scot gives 28 days for police fixed penalty notices generally, the same as the Scottish Courts. The 21 days belongs to parking and bus lane notices only. Say which kind of notice when quoting either. The answer must still tell the person to check the notice.
2. **mygov.scot has no page giving "£100 and 3 points" for speeding.** No Scottish plain-English page read so far states the speeding amount or points, so the Scottish speeding figure remains unsupported by any unit in this knowledge base, and the partial-coverage warning stays.

**Decision for the fetcher:** nidirect (2 pages) is worth adding as `guidance` with `extent: [NI]`. For Scotland, the Scottish Courts page is worth adding (28 days, 50% increase) with `extent: [S]`, and the mygov.scot general page with a review flag for its 2018 date. The mygov.scot parking page is not road traffic law proper and is left out.



## Options 2 and 3 done (2026-12-29)

Four pages fetched with a new fetcher (`tools/fetch/devolved.py`, `tools/normalise/devolved.py`), as `level: guidance`, `binding: guidance`, licence `OGL`:

| Unit | Territory (stated, quoted in `curation/extent.yaml`) | Version date |
|---|---|---|
| `nidirect/articles/fixed-penalties-motoring-offences` | NI | 2026-05-14 (page metadata) |
| `nidirect/articles/speed-limits-and-penalties-breaking-them` | NI | 2026-11-26 (page metadata) |
| `scotcourts/taking-action/paying-a-fine/police-scotland-fixed-penalty-notices` | S | 2026-12-29: the page shows no date, so this is the retrieval date, and the unit is flagged |
| `mygovscot/police-fiscal-warning-penalty` | S | 2018-05-04 (page metadata); flagged as old |

- nidirect's robots.txt asks for a crawl delay of 10 seconds, which the fetcher keeps.
- The 21 vs 28 day point stays as corrected: the Scottish pages say 28 days for police fixed penalty notices; the 21 days on mygov.scot is for parking and bus lane notices, whose page was not fetched.
- The mygov.scot parking page was left out, as decided.
- Still no Scottish page states an amount or points for speeding, so the Scottish partial-coverage warning still says the usual fine and the speeding amount cannot be given. The server's warning texts were updated to say which pages are held.
- Test questions rt-039 to rt-042 and smoke questions S11 and S12 cover the new pages.
- A side fix: table cells that contained `<br>` kept a raw newline, which split the Markdown row. They are now joined with a space (this also changed four Sentencing Council tables).
- Still open: option 1 (the Scottish death-by-driving guideline), and the Schedule 2 graduated fixed penalties of the 2007 NI Order.


## Option 1 checked: Scottish death-by-driving guideline (2026-12-29)

Read at source; nothing added to `data/` yet.

- **Licence:** https://www.scottishsentencingcouncil.org.uk/crown-copyright/ (originally published 1 August 2023): "You may use and re-use the information featured on this website (excluding logos and photographs) free of charge in any format or medium, under the terms of the Open Government Licence." Third-party material is excluded. robots.txt allows the guideline page and its `/media/` PDF (it disallows only system folders such as `/umbraco/` and `/bin/`).
- **Document:** `https://www.scottishsentencingcouncil.org.uk/media/ytuhsy0m/statutory-offences-of-causing-death-by-driving-sentencing-guideline.pdf` (22 pages, 543 KB). "Effective from 16 January 2024"; applies to offenders sentenced on or after that date. The site says the High Court approved it on 31 October 2023 and that it is at Stage 8 (monitoring and review). It covers Road Traffic Act 1988 s.1 (dangerous driving), s.3A (careless driving under the influence), s.2B (careless or inconsiderate driving) and ss.3ZB and 3ZC (unlicensed, uninsured or disqualified drivers).
- **It does give ranges, unlike the speeding case.** For s.1: level A 7-12 years' custody, B 4-7, C 2-5; maximum life; minimum disqualification five years and until an extended test is passed. s.2B: level A Level 2 community payback order to 2 years' custody, level B Level 2 community payback order, level C a fine of up to £10,000 to a Level 2 community payback order (the s.2B maximum is 5 years); minimum disqualification 12 months. ss.3ZB/3ZC: maximum 2 years (unlicensed or uninsured) or 10 years (disqualified), with minimum disqualification 12 months or 2 years. s.3A has a 3 by 3 table (level of intoxication against seriousness).
- **Extraction is the risk.** `pdftotext -layout` **mis-aligns table rows**: it printed the s.1 range table with 7-12 years against level B and a blank against A. `pdftotext -raw` gives A 7-12, B 4-7, C 2-5, which is correct. The seriousness-feature matrices (three columns of free text) come out in broken order in either mode. A fetcher must use raw mode and every table needs a person to check it against the PDF. The PDF also lost its en dashes in extraction (a replacement character appears).
- **Nothing else road-related is newer.** The approved list holds six guidelines: rape (two), rape of a young child, sentencing young people, the sentencing process, principles and purposes. None other is about road traffic.
- **Cost if built:** a new fetcher (PDF, a new publisher, change detection on the PDF text), a new extraction tool (poppler's `pdftotext`, or a Python library, as a dependency), an extent entry for Scotland, a level `guideline` with `binding: binding`, and a manual table check. Medium effort; useful only for the rare death-by-driving questions.


## Options 1 and the Scottish speeding gap done (2026-12-29)

**Scottish speeding fixed penalty.** The law already held gives the answer for Scotland: speeding (RTRA 1984 s.89(1)) is listed in Schedule 3 to the Road Traffic Offenders Act 1988 **as it applies in Scotland**; Schedule 2 shows it endorsable ("3-6 or 3 (fixed penalty)" points, Level 3 maximum fine); item 4 of Schedule 1 to the Fixed Penalty Order 2000 sets £100 for "any other fixed penalty offence involving obligatory endorsement". The gap was Schedule 3 itself, which legislation.gov.uk publishes in two versions (England and Wales, and Scotland). The normaliser took the England and Wales one, so the Scottish version is now a separate unit, `ukpga/1988/53/schedule/3/scotland` (the suffix is the address legislation.gov.uk uses), and the validator needed 14 more Acts and Orders listed as cited-but-not-fetched. Still not available: a usual court fine for Scottish speeding (no guideline) and a Scottish plain-English page.

**Scottish death-by-driving guideline.** Added as `scottish-sentencing/guidelines/statutory-offences-of-causing-death-by-driving` (new fetcher `tools/fetch/scottishsc.py`, parser `tools/normalise/scottishsc.py`, dependency `pypdf`). What it holds: all 40 numbered paragraphs, the sentencing range for each offence, the maximums and minimum bans, the standard of driving and intoxication tables (s.3A), the seriousness tables of ss.2B, 3ZB and 3ZC, and the page 2 applicability table. What it does not hold: the s.1 seriousness feature table and the four aggravating and mitigating factor tables (PDF pages 5, 7, 12, 16 and 20). Their columns cannot be attributed from the PDF text, so a marker names the page. The parse fails if paragraphs 1 to 40 are not all found in order, if an anchor moves, or if the PDF no longer has 22 pages, so a revised guideline is never half-read. Every table must still be checked against the PDF by a person (the unit is flagged).
