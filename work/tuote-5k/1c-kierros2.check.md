# Check report: 1c-vaihtoehdot.md and 1c-kaytannot.md (round 2, recheck)

8 web searches. payhip.com, help.payhip.com, stat.fi and sttinfo.fi were blocked, so the checks rest on search snippets.

## 1c-vaihtoehdot.md: PASS
- All 12 earlier errors are fixed, and all arithmetic was recomputed.
- The ranking B, F, A, C, E follows the stated rule (fewest "no", then most "yes", then fewer sales). The tie-break is marked Inference.
- Could not verify: VAT 25,5 %, the platform fees other than Payhip, the Lemon Squeezy dates, the KDP terms, the Chrome Web Store payment shutdown, WPS, Info Norden, and the scope of the Tilastokeskus 81 % figure (a 2026 edition exists and was not checked).

## 1c-kaytannot.md: FAIL (6 errors, not fixed; budget used up)
1. Line 22: Payhip quote "We assume full responsibility for collecting, reporting and paying these taxes..." was not found word for word. The snippets say Payhip can "take on full responsibility" for EU digital VAT, and one review calls it a partial merchant of record.
2. Line 22: quarterly reporting by Payhip is not in any reachable source.
3. Line 25: Payhip handling US sales tax from 1.7.2026 is not confirmed. A snippet says the seller keeps sales tax duties outside the EU and UK.
4. Line 125: an ad label is stated as required and attributed to KKV. 1b-kaytannot.md section 6 says it is a safe default (Inference) and that leaving it out is not automatically illegal. The 2026 recommendation is from Keskuskauppakamari.
5. Line 84: "seven official flag days" is not supported. The statute 1259/2025 also covers election days and the presidential inauguration day.
6. Line 89: almanakka.helsinki.fi is wrongly marked "(no Finnish source found)", and the URL differs from the one search returned.

## Passed in 1c-kaytannot.md
- All 2027 and 2028 holiday and flag day dates, recomputed (Easter 28.3.2027 and 16.4.2028).
- Payhip tiers: Free 5 %, Plus 29 $ a month with 2 %, Pro 99 $ a month with 0 %.
- Payhip leaves refunds to the seller, and the receipt shows the seller's email.
- The withdrawal-right text matches 1b.
- Statistics Finland open data is CC BY 4.0, and the source must be named "Tilastokeskus".

## Gaps noted
- The calendar does not include election days or the inauguration day; parliamentary elections fall in 2027.
- Juhannusaatto, jouluaatto and tapaninpäivä are missing from the holiday list.
- F sells to companies, but the withdrawal right covers consumers only. The file does not say so.
- Only § 16 of chapter 6 of the Consumer Protection Act was rechecked; §§ 14 and 24 were not.
