# Pending amendments checked against the amending text (2026-12-30)

The independent review (`docs/VERIFY-independent-review.md`) marked 18 questions UNSURE or FIX because the provisions they rely on have unapplied (pending) amendments, which `data/` records only as a count. This note reads each amending provision from legislation.gov.uk (data.xml) and records whether it touches what the answer says. Done by the assistant, not by a person or the independent reviewer. The four fixes (rt-008, 013, 014, 036) were also checked against the data: r.30.5(1)(b) "no collection order is in force"; approach-to-fines "Unlimited (for offences committed after 13 March 2015)"; speeding guideline "Maximum: Level 3 fine (level 4 if motorway)"; `nisi/1995/2994/article/12` titled "Careless, and inconsiderate, driving".

## Schedule 2 to the Road Traffic Offenders Act 1988 (nine questions)
The 23 pending changes come from five Acts. Only one touches a row any question uses.

| Amending provision | What it does | Touches our rows? |
|---|---|---|
| Road Safety Act 2006 s.17 | Replaces the **speeding (RTRA s.89(1))** points entry with "2-6 or appropriate penalty points (fixed penalty)" | **Yes, speeding points** (rt-002, 012, 043). Not in force; current text "3-6 or 3 (fixed penalty)" stands, but the answer will change when it commences |
| Road Safety Act 2006 ss.15(4), 18(6), 39(3); Sch 6 para 33 | New rows (alcohol ignition interlock, speed assessment equipment detection device s.41C, licence surrender s.98A); driving-instruction rows | No |
| Criminal Justice Act 2003 Sch 26 para 38 | "3 months" becomes "51 weeks" for the drink-driving rows (RTA ss.4(2), 5(1)(b), 7, 7A) | No (s.172, 41D, 103, 143, 14 and speeding are not among them) |
| Crime and Policing-type Act 2026 (c.20) s.10, s.141 | New rows: fly-tipping points (Part 2) and cycling offences | No |
| Automated Vehicles Act 2024 (c.10) ss.53, 54, Sch 4 | New rows for automated vehicle offences | No |

Rows used and untouched: s.172 (rt-005), s.41D (rt-007), s.103 (rt-016), s.143 (rt-013), s.14 (rt-017), and the speeding fine and endorsement columns (rt-002, 012, 014, 043).

## Other provisions
| Question | Provision | Pending change | Effect on the answer |
|---|---|---|---|
| rt-003 | RTOA s.29 | s.29(2A) "Subsection (1)(b) has effect subject to section 30A(4)" (Road Safety Act 2006 s.34): reduced points after a course | None while not in force |
| rt-020 | RTOA s.34A | Coroners and Justice Act 2009 Sch 21 para 90(3): disregard extension periods when calculating the reduction | Refines the calculation; the general rule in the answer stands |
| rt-024 | NI Order 1995 art 13 | NI 2016 Act s.2: omits the definition in art 13(2) and inserts art 13A with limits 22 / 50 / 67 (breath, blood, urine; 9 / 20 / 27 for specified persons) | **Would lower the NI limits when commenced.** Current answer (35 / 80 / 107) is right at the as-at date |
| rt-026 | NI Order 1996 art 40(3) | CJA 2009 Sch 21 para 92(6): "(disregarding any extension period ...)" | None on the points figures |
| rt-029 | NI Order 1996 art 59 | NI 2016 Act s.8: new (2A) and (4): completing an approved course counts as a circumstance | The power to prescribe the amount is unchanged |
| rt-035 | NI Offences Order 1997 Sch 1 item 47 | SR 1999/354 art 2 deletes only "except when the offence is committed by the holder of a temporarily restricted licence" | Article 43 (speed limit) stays a fixed penalty offence; £60 stands |
| rt-037 | NI Order 1984 art 5(2) | Criminal Justice (NI) Order 1994 art 3(2) substitutes a table with the same amounts (level 3 = £1,000) | None |
| rt-043 | RTOA Sch 3 (Scotland) | Road Safety Act 2006 s.18(7): new row for s.41C | None for speeding; speeding points as rt-002 |

## Limits of this check
- It reads each amending provision; it does not check whether any has since been commenced, which the data cannot show.
- rt-024 and rt-002/012/043 carry a note in `questions.yaml`: their answers are right at the as-at date and will change when the named amendment commences.
- All 45 questions are now `verified: true`. 27 were checked by an independent AI reviewer, and 18 by this reading of the amending text. No question has been checked by a person.
