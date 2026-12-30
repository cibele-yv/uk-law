# Independent review of tests/road-traffic/questions.yaml (rt-001 to rt-045)

Reviewer: independent, sceptical. Basis: quoted text in `data/` (read via the worksheet generator and the data files), the saved PDF, and the raw CLML XML under `raw/legislation/` for the identity of pending ("unapplied") changes. Nothing was edited. This is legal information, not legal advice.

## How "unapplied changes" were judged

`data/` only carries a count. To judge whether a pending change could touch an answer I read `UnappliedEffect` elements in `raw/legislation/.../*.xml` (the same elements `tools/normalise/clml.py` counts). Rule applied:

- Pending change sits in a provision the answer relies on (or in a table whose rows cannot be told apart): **UNSURE**.
- Pending change is confined to a differently numbered paragraph the answer does not use: OK with a caveat.
- Whole of `ukpga/1988/53/schedule/2` Part 1 (23 pending changes, all "words inserted/substituted/repealed Sch. 2 Pt. 1" from Road Safety Act 2006, Criminal Justice Act 2003 Sch 26, Crime and Policing Act 2026, Automated Vehicles Act 2024; flagged prospective) cannot be narrowed to a row, so every answer that rests on a Schedule 2 row is UNSURE even though the quoted row supports it.

Also noted: `wsi/2022/800/article/1,2` and `ssi/2019/83/regulation/2` carry "as-made text only: no revised version is published". `unapplied_changes: 0` there means "unknown", not "none".

## Results per question

| id | nation | verdict | reason | corrected answer / sources |
|---|---|---|---|---|
| rt-001 | E&W (assumed) | OK | s.1(1) "period of two years beginning with the day on which he becomes a qualified driver"; s.2(1)(c) "penalty points ... number six or more"; s.3(1) revoke licence. All E,W,S, 0 pending. | |
| rt-002 | E&W (assumed) | UNSURE | Content supported: Sch 2 RTRA s.89 row "3-6 or 3 (fixed penalty)"; guideline Band B (41-50 in a 30) "Disqualify 7 - 28 days OR 4 - 6 points". Sch 2 has 23 pending changes that cannot be tied to the row. | No change to text if a human clears Sch 2. |
| rt-003 | E&W (assumed) | UNSURE | s.35(1),(2) match the answer word for word (12 or more; 6 months / 1 year / 2 years; 56 days; 3 years; mitigation). s.29(2) gives the three-year rule. s.29 has 1 pending change: insertion of s.29(2A) (Road Safety Act 2006 s.34(2)), whose content is not in `data/`, and it concerns which points are counted. | Keep answer; clear s.29(2A) first. |
| rt-004 | E&W (assumed) | OK | s.1(1)(a)-(c): warned at the time, or summons / notice within "fourteen days of the commission of the offence". E,W,S, 0 pending. Answer omits that a summons served within 14 days also suffices (not wrong). | |
| rt-005 | E&W (assumed) | UNSURE | Content supported: Sch 2 row RTA s.172 "Level 3", points "6", endorsement "Obligatory, if committed otherwise than by virtue of subsection (5) or (11)"; guideline table "Level 3 | £1,000", "Must endorse and impose 6 points". Sch 2 pending (see above). | |
| rt-006 | E&W (assumed) | OK | s.71 registration as a fine; s.72(1)(b) "within twenty-one days of the date on which the person making it received notice of the registration", s.72(2)(a)/(b); rule 29.4(2) "not more than 21 days after service of notice of the registration"; MCA s.14(1) declaration within 21 days of the date. All 0 pending. Note r.29.4 and s.72 word the start of the 21 days slightly differently (service v. receipt). | |
| rt-007 | E&W (assumed) | UNSURE | Content supported: s.41D(b) hand-held phone; Sch 2 row "(b) 6, in the case of an offence under section 41D(b)"; fixed penalty item 1A "section 41D(b) ... £200". Sch 2 pending. | |
| rt-008 | E&W (assumed) | FIX ANSWER | s.55(3) "plus one-half"; s.72(2); r.29.4; fine bands in approach-to-fines all supported. But r.30.5(1)(b) allows varying payment terms only where "no collection order is in force", and the application must explain circumstances not yet considered. The draft states the power without that limit. | Answer: "An unpaid fixed penalty can be registered for enforcement as a fine of the fixed penalty plus one-half (RTOA s.55(3), s.71). A statutory declaration served within 21 days of notice of registration voids the registration in the two cases in s.72(2) (Criminal Procedure Rules 29.4). Court fines are set by reference to income (fine bands). The defendant can apply in writing to remit the whole or part of a fine, or, where no collection order is in force, to vary payment terms, explaining what relevant circumstances have not yet been considered (rule 30.5)." Sources unchanged. |
| rt-009 | Wales | OK (caveat) | Art 2(1) "reduced to 20 miles per hour", art 1(3) in force 17 Sept 2023, applies in Wales; s.82(1)(a) 200 yards; s.81(1) 30 mph. Caveat: art 1/2 are as-made only (no revised text), extent "assumed" W. Answer also does not mention the s.82(2) traffic authority direction. | |
| rt-010 | England | OK | s.81(1) "30 miles per hour"; s.82(1)(a) "lamps placed not more than 200 yards apart"; s.82(2) direction. E,W,S, 0 pending. | |
| rt-011 | Scotland | OK (caveat) | s.4(1) unfit through drink or drugs; s.5A(8)(b) limits specified by Scottish Ministers; SSI 2019/83 reg 2 table "Delta-9-Tetrahydrocannabinol | 2"; GOV.UK "The law does not cover Northern Ireland". Caveat: the SSI is as-made only. | |
| rt-012 | E&W (assumed) | UNSURE | Content supported (Sch 2 "3-6"; guideline Band B 4-6 points or 7-28 days; Band B 100% / 75-125%; s.172 6 points, level 3). Sch 2 pending. | |
| rt-013 | E&W (assumed) | FIX SOURCES (also UNSURE, Sch 2) | £300 (SI 2000/2792 item 2), level 5, "6-8" points, "Discretionary" disqualification all in the listed text. But "unlimited for offences after 13 March 2015" is in none of the listed sources; it is only in approach-to-fines (and guidelines). | Add `sentencing/supplementary-information/approach-to-fines` (Level 5 "Unlimited (for offences committed after 13 March 2015)"). Optionally also `sentencing/guidelines/no-insurance-revised-2017`. |
| rt-014 | E&W (assumed) | FIX ANSWER (also UNSURE, Sch 2) | Item 4 "Any other fixed penalty offence involving obligatory endorsement | £100" and Sch 2 "Level 3" support the draft. But the speeding guideline says "Maximum: Level 3 fine (level 4 if motorway)" and GOV.UK says "maximum of £1,000 (£2,500 if you were driving on a motorway)". The Sch 2 row shown does not mention motorways, so legislation and guidance appear to differ; the draft is silent. | Answer: "£100 fixed penalty; if it goes to court, a fine up to level 3 on the standard scale (the Sentencing Council guideline and GOV.UK give level 4 / £2,500 on a motorway; Schedule 2 as quoted shows level 3 only)". Add source `sentencing/guidelines/speeding-revised-2017`. Note `govuk/speeding-penalties` extent is "assumed" and the text mentions Scotland/NI. |
| rt-015 | England | OK | s.11 "35 microgrammes ... 80 milligrammes ... 107 milligrammes"; GOV.UK table agrees. 0 pending. | |
| rt-016 | E&W (assumed) | UNSURE | Content supported: s.103(1)(b); Sch 2 "(a) 6 months or level 5 ... both", "Discretionary", "Obligatory", "6"; guideline "Maximum: Unlimited fine and/or 6 months", "must impose 6 points". s.103 extent E,W stated. Sch 2 pending. | |
| rt-017 | E&W (assumed) | UNSURE | Content supported: reg 5(1) "shall wear an adult belt"; Sch 2 s.14 "Level 2"; approach-to-fines "Level 2 | £500"; GOV.UK "up to £500". Sch 2 pending. | |
| rt-018 | E&W (assumed) | OK | s.47(1) offence; "appropriate period" twelve months; GOV.UK "You cannot drive or park your vehicle on the road if the MOT has run out". 0 pending. Answer omits the three-year rule (s.47(2)); not wrong. | |
| rt-019 | E&W (assumed) | OK | s.108(1)(a),(b). E,W stated, 0 pending. | |
| rt-020 | E&W (assumed) | UNSURE | s.42(3)(a)-(c) matches (0 pending). s.34A matches ("not less than three months", "not more than one quarter", ban "not less than twelve months") but has 4 pending Coroners and Justice Act 2009 Sch 21 para 90(3) changes to s.34A(1)(b), (5), (6) and new (7A), which directly bear on the answer. | |
| rt-021 | E&W (assumed) | OK | s.29(3)(a),(b) "level 3 ... five times ... whichever is the greater"; (3A) level 4. E,W,S,NI, 0 pending. | |
| rt-022 | England | OK | Reg 2 table matches all 17 figures in the draft (amphetamine 250 ... temazepam 1000). E,W, 0 pending, revised text. | |
| rt-023 | E&W (assumed) | OK | s.142(1) vary or rescind "in the interests of justice"; s.142(2) rehearing before different justices. Optional addition: powers unavailable after Crown Court / High Court determination (s.142(1A),(2A)). | |
| rt-024 | Northern Ireland | UNSURE | Art 13(2) "35 ... 80 ... 107" and art 16(1) support the answer, and GOV.UK agrees. Art 13 has 1 pending change: "word repealed art. 13(2)" (Road Traffic (Amendment) Act (NI) 2016 Sch 2); which word cannot be told, and it is the paragraph holding the definition. | |
| rt-025 | Northern Ireland | OK | Art 168A(1)(a)-(c). NI stated, 0 pending. Answer gives the offence only (no penalty), which is all the source supports. | |
| rt-026 | Northern Ireland | UNSURE | Art 40(1)-(3) match. 1 pending change: words inserted in art 40(3) (Coroners and Justice Act 2009 Sch 21 para 92(6)); art 40(3) defines "the minimum period" the answer refers to. | |
| rt-027 | Northern Ireland | OK | Art 90(1) "not lawful ... to use, or to cause or permit any other person to use, a motor vehicle on a road or other public place unless" insured. 0 pending. | |
| rt-028 | Northern Ireland | OK (caveat) | Art 140(1)(a),(b) match. 1 pending change is only the insertion of art 140(2ZA) (Mental Capacity Act (NI) 2016 Sch 10 para 16); para (1) is untouched. | |
| rt-029 | Northern Ireland | UNSURE | Art 59(1),(3) match the answer. Art 59 has 2 pending changes: new art 59(2A) and art 59(4) (Road Traffic (Amendment) Act (NI) 2016 s.8), both in the amount provision. | |
| rt-030 | Northern Ireland | OK | Art 36(1) "30 miles per hour"; (2) order; (3) "at times, on days or during periods". 0 pending. | |
| rt-031 | Scotland | OK | SSI 2014/328 reg 2(a)-(c): 22 / 50 / 67. S stated, 0 pending. | |
| rt-032 | Scotland | OK | s.214(1) "at least seven days"; (2); (7); (8); (9). S stated, 0 pending. | |
| rt-033 | Scotland | OK (caveat) | s.175(2)(a), s.175(7), s.176(1)(a) "within one week". s.175 has pending changes only to the s.175(1)(ca)/(4)(f) provisions (Children (Care and Justice) (Scotland) Act 2024), not used by the answer. | |
| rt-034 | Scotland | OK (caveat) | s.136(1)(a) six months; (2) "unless the enactment fixes a different time limit". Only pending item is an "applied s.136(3)" effect, which does not change the wording. Answer is general (not road-traffic specific); that matches the question as asked. | |
| rt-035 | Northern Ireland | UNSURE (also FIX SOURCES) | 2007 Order item 54 "Any other fixed penalty offence involving obligatory endorsement | £60". But `nisr/1997/369/schedule/1` is status "prospective" with 31 pending changes, including words deleted from item 47 (Article 43, "Contravening speed limit"), so whether Art 43 is currently a fixed penalty offence cannot be settled from the data. The link "speeding involves obligatory endorsement" is not in either listed source. | Add `nisi/1996/1320/schedule/1` (Article 43 "Contravening speed limit ... Obligatory ... 3-6"; itself 5 pending). Answer text unchanged once cleared. |
| rt-036 | Northern Ireland | FIX SOURCES | Item 25A "A fixed penalty offence under Article 12 of the Road Traffic (Northern Ireland) Order 1995 | £100" supports £100, but nothing listed says Article 12 is careless driving. | Add `nisi/1995/2994/article/12` (title "Careless, and inconsiderate, driving", in force, 0 pending). |
| rt-037 | Northern Ireland | UNSURE | Art 5(2) table shows level 3 = £1,000 (as at 2006-01-01), but the 2 pending changes are prospective amendments to art 5(2) and 5(3) (Criminal Justice (NI) Order 1994). The draft answer itself mentions them; they target the very table relied on. | |
| rt-038 | Scotland | OK | s.225(2) "3 | £1,000". S stated, 0 pending. | |
| rt-039 | Northern Ireland | OK | nidirect: non-endorsable "within 21 days", endorsable "within 21 days", conditional "within 28 days". Matches art 58 (21 days) and art 80 (28 days) of `nisi/1996/1320` in `data/`. Optional: add art 58 and 80 as law sources. | |
| rt-040 | Northern Ireland | OK | nidirect "£60.00 and three penalty points", "offender levy of £5.00" for 18 and over; item 54 £60. 0 pending. | |
| rt-041 | Scotland | OK | SCTS: "28 days to make payment in full or request a court hearing"; "increased by 50% and registered for enforcement as if the fine had been imposed by a court". Guidance only; answer says so. | |
| rt-042 | Scotland | OK (caveat) | mygov.scot: "on-the-spot fine for a minor offence"; "within 28 days, they'll go up in value and be registered with the court"; hearing request within 28 days. Page dated 4 May 2018 (answer says so). | |
| rt-043 | Scotland | UNSURE (also FIX SOURCES) | Sch 3 (Scotland) lists "RTRA section 89(1) Speeding offences"; Sch 2 "3-6 or 3 (fixed penalty)"; item 4 £100. Sch 2 has 23 pending changes; Sch 3 (Scotland) has 1 (Road Safety Act 2006 s.18(7), words inserted). The answer relies on CP(S)A s.225 (level 3 = £1,000) which is not in the sources. | Add `ukpga/1995/46/section/225` to `expected_sources`. |
| rt-044 | Scotland | OK | Guideline paras 12-14: A 7-12, B 4-7, C 2-5 years' custody; life maximum; five years' minimum ban and extended test. Unit matches the PDF (see below). Answer correctly says the level features table is not held. | |
| rt-045 | Scotland | OK | Paras 36-37: unlicensed/uninsured 2 years and 12 months; disqualified drivers 10 years, minimum two years and extended test. Consistent with Sch 2 row 3ZC "10 years". | |

## Guideline unit: `scottish-sentencing/guidelines/statutory-offences-of-causing-death-by-driving`

Method: pypdf `extract_text(visitor_text=...)` giving x/y of each fragment on pages 2, 6, 9, 10, 11, 14, 15, 18, 19; plain-text n-gram comparison of paragraphs 1-40 against the PDF text.

| Table / item | Result | Notes |
|---|---|---|
| Applicability table (PDF p2) | PASS | s1 -> dangerous driving 4-8; s3A -> 9-13; s2B -> 14-17; ss3ZB/3ZC -> 18-21. Wrapped cell text ("... drink or drugs", "... disqualified drivers") sits in the right row. |
| s.1 sentencing range (p6) | PASS | A 7-12, B 4-7, C 2-5 years' custody, rows by y position. |
| s.3A standard of driving (p9) | PASS | A "not far short of dangerous driving", B "does not fall into level A or C", C "momentary inattention", by x column. |
| s.3A level of intoxication (p10) | PASS | Level 1 (x 44-97): 71 ug or above; Level 2 (x 220-272): 45-70 ug; Level 3 (x 395-418): 23-44 ug, plus drug / specimen wording in the correct columns. |
| s.3A sentencing range matrix (p10) | PASS | Level 1: 7-12 / 4-7 / 2-5; Level 2: 4-7 / 2-5 / 1-3; Level 3: 2-5 / 1-3 / "Level 2 community payback order - 18 months' custody" (column C). Rows = intoxication, columns = driving standard, as the unit says. |
| s.2B seriousness (p14) | PASS | Same A/B/C wording as s.3A standard of driving. |
| s.2B sentencing range (p15) | PASS | A "Level 2 CPO - 2 years' custody"; B "Level 2 CPO"; C "Fine of up to £10,000 - level 2 CPO". |
| ss.3ZB/3ZC seriousness (p18) | PASS | A "Driving while disqualified"; B "Driving only while uninsured and/or unlicensed". |
| ss.3ZB/3ZC sentencing range (p18) | PASS | A "Level 2 CPO - 2 years' custody"; B "Level 1 - level 2 CPO". |
| Paragraphs 1-40 | PASS | Numbered 1-40 in order, no gaps. Text matches the PDF; the only n-gram misses were punctuation and hyperlink spacing (paras 2, 5, 6, 7) and the layout interleaving of footnote marker 2 in para 20 (visual dump confirms the order). In raw extraction the PDF prints paras 29-30 before 28 on page 15; the unit's order is correct. |
| Footnotes 1-5 and the footnote about the prescribed limit | PASS | Wording identical (s.35C; 22 ug in 100 ml breath). Footnote 2 is printed after the s.3A range table, not beside para 20; harmless. |
| Omitted factor tables (pp 5, 7, 12, 16, 20) | PASS | Each page is a table only (p5 Step 1 features, "NATURE OR MANNER OF DRIVING" etc.; pp 7, 12, 16, 20 "AGGRAVATING / MITIGATING"). Each has a visible `> [Table not reproduced ...]` marker at the right place in the unit, and the front matter `review` lists all five. No other page was dropped (pages 1, 8, 13, 17, 21, 22 are title, step 4 paragraphs 16/25/32/40 and the back page). |

Cosmetic only: the bold captions ("Sentencing range by level of intoxication (rows) and standard of driving (columns)", "Seriousness", "Standard of driving") are parser labels; the PDF uses column headers "STANDARD OF DRIVING", "LEVEL OF INTOXICATION", "SERIOUSNESS / LEVEL / RANGE". No cell, number or wording differs.

## Safe to mark `verified: true` (verdict OK only)

rt-001, rt-004, rt-006, rt-009, rt-010, rt-011, rt-015, rt-018, rt-019, rt-021, rt-022, rt-023, rt-025, rt-027, rt-028, rt-030, rt-031, rt-032, rt-033, rt-034, rt-038, rt-039, rt-040, rt-041, rt-042, rt-044, rt-045 (27).

Caveats to keep in mind when ticking: rt-009 and rt-011 rest on as-made-only instruments; rt-028, rt-033, rt-034 have pending changes that I judged confined to other provisions (a human may prefer to downgrade them); rt-039, rt-041, rt-042 are guidance, which the answers say.

## Not safe

- FIX ANSWER: rt-008, rt-014
- FIX SOURCES: rt-013, rt-036
- UNSURE: rt-002, rt-003, rt-005, rt-007, rt-012, rt-016, rt-017, rt-020, rt-024, rt-026, rt-029, rt-035, rt-037, rt-043

Nine of the UNSURE cases (rt-002, 005, 007, 012, 016, 017, plus rt-013, 014, 043 which also have other faults) turn on one thing: Schedule 2 to the Road Traffic Offenders Act 1988 has 23 pending changes that `data/` cannot attribute to rows. Someone should check those against legislation.gov.uk; if the speeding, s.172, s.41D, s.103, s.143 and s.14 rows are unaffected, those questions become OK without any change to the answer text.

## Summary

| Verdict | Count |
|---|---|
| OK | 27 |
| FIX ANSWER | 2 |
| FIX SOURCES | 2 |
| UNSURE | 14 |
| Total | 45 |

Guideline unit: all tables, all 40 paragraphs and the five omitted-table markers match the PDF; no discrepancies found.
