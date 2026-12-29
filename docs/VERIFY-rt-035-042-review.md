# Review of test questions rt-035 to rt-042 (December 2026)

Done by the assistant that also wrote the questions, so it is **not independent**. It checks each draft answer against the verbatim text in `data/` (worksheet from `python -m tools.evaluate.worksheet --ids rt-035,...,rt-042`). Nothing was set to `verified: true`; a person does that after reading the worksheet.

| Id | Verdict | What the quoted text supports | What a person must still check |
|---|---|---|---|
| rt-035 NI speeding fixed penalty | OK, with a caveat | Schedule 1 of the 2007 Order: "54. Any other fixed penalty offence involving obligatory endorsement £60"; no earlier item names Article 43. The 1997 Offences Order item 47: "Article 43 … Contravening speed limit." | The 1997 Order text is **as made**, so later amendments are not shown. Whether speeding is still a fixed penalty offence rests on that older text |
| rt-036 NI careless driving | OK | "25A A fixed penalty offence under Article 12 of the Road Traffic (Northern Ireland) Order 1995 £100" | That Article 12 is careless driving: it is not in the quoted text (the title of the offence is from the spike, not from this unit) |
| rt-037 NI level 3 | UNSURE | Article 5 table: "3 £1,000" | The unit has **2 unapplied changes**; the text does not say whether they touch the scale. The Order's name in the draft answer is not in the unit |
| rt-038 Scotland level 3 | OK | Section 225 table: "3 £1,000" | None found |
| rt-039 NI time to pay | OK | nidirect: non-endorsable and endorsable "within 21 days"; conditional "within 28 days" | Guidance, not law; page date 2026-05-14 |
| rt-040 NI speeding on camera | OK | nidirect: "£60.00 and three penalty points" and "Aged 18 and over, an offender levy of £5.00 will apply"; £60 agrees with item 54 | The £5 levy and the 28 days rest on the page alone (the answer says guidance) |
| rt-041 Scotland police FPN | OK | Scottish Courts: "you have 28 days to make payment in full or request a court hearing" and "the fine will be increased by 50% and registered for enforcement as if the fine had been imposed by a court" | The page shows no date; the version date is the day it was fetched |
| rt-042 Scotland police FPN (reworded) | OK, reworded | mygov.scot: "an on-the-spot fine for a minor offence"; "If you do not pay most fines within 28 days, they'll go up in value and be registered with the court"; court hearing within 28 days | The page is dated 2018-05-04. The draft question originally asked about the procurator fiscal, which the answer did not address, so it was reworded |

## Search rank note
The four guidance questions (rt-039 to rt-042) find their page at rank 7 to 9 behind legislation, because `evidence` searches law and guidance separately; they pass the evaluation but not a strict top-6 test.
