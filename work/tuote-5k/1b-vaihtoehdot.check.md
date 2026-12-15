# Check report: work/tuote-5k/1b-vaihtoehdot.md (round 1)

Verdict: FAIL. No source opened (yrittajat.fi, aalto.fi, stat.fi, vero.fi all ENOTFOUND). All VAT conversions and customer counts recomputed and correct except error 1. No option is in construction.

## Errors to fix
1. Option 1 check line: 634 x 7.89 = 5 002.26, not 5 001.26. (634 itself is correct.)
2. Options 1, 2, 3 and 5 list answering support messages or questions as agent tasks. That is customer contact and conflicts with the constraint; the file does not flag it. For each option state how support works without contact (self-serve FAQ, no reply channel, or agent drafted replies sent only after owner approval) and how many such approvals per week it means.
3. Option 6 relies on Etsy, whose listing fee (0.20 USD per listing) is an upfront cost and conflicts with 0 EUR unless paid from sales. Flag it.
4. Options 1 and 2 (voice AI app, dictation app) very likely need paid speech and language model APIs, hosting and app store fees (Apple 99 USD/year); options 3 and 6 rely on Canva without saying whether the free plan is enough. Test each option against 0 EUR and state which costs are deducted from sales and which are upfront.
5. Sources list says "(accessed 2026-12-15)" for all 23 although no page was opened. Change to "(hakutulos, sivua ei avattu)".
6. Statistics Finland figures: year mismatch (41 % called 2025, 76 % / 74 % listed as 2026 but undated in the body), combined as if one period. Give the year for each figure.
7. Source 22 (Gumroad) listed but not cited. Cite or remove.

## Also
"(no Finnish source found)" missing on options 2 and 6 comparison prices, and on the Replika fine and Substack fee claims.

## Could not verify
Statistics Finland figures, Yrittajat and Aalto course prices, all international prices (Character.ai, Replika, Wispr Flow, Willow, Superwhisper, Payhip, Etsy, Substack), Replika fine (secondary source), absence of Finnish competitors.
