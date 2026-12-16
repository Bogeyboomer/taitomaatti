# Check report: 1f-vaihtoehdot-2.md

Checker round 2 of 2 in the 1f budget. About 40 claims checked, 7 searches. Direct fetches failed (hosts do not resolve here): documentation.pubg.com, developer.pubg.com, pubglookup.com, store.steampowered.com. Most checks rest on search result text.

## Errors

| # | Claim | Problem | Source |
|---|---|---|---|
| 1 | Aimlabs is app 824270, free, supports 400+ FPS games | 824270 is KovaaK's. Aim Lab is app 714010. "400+ games" and "free" not confirmed. | store.steampowered.com/app/824270, /714010 (search results) |
| 2 | Aim Trainer Pro: PUBG listed, Mixed, 118 reviews, cited as app 915540 | Numbers right, app wrong: they belong to 773390 (Aim Trainer Pro). 915540 is Aim Master. | store.steampowered.com/app/773390 |
| 3 | C1 gap: "PUBG-specific sensitivity import missing from at least one competitor", "partial gap" | Weaker than stated. Aim Trainer Pro lists PUBG for sensitivity matching, and mouse-sensitivity.com offers free PUBG converters (also PUBG to Aim Lab, cm/360). Only zoom/ADS conversion is premium. | mouse-sensitivity.com/n/pubg-battlegrounds/ , /n/pubg-battlegrounds-to-aimlabs/ |
| 4 | Steamworks 100 USD "refunded later" | Non-refundable. Recouped only after 1 000 USD Adjusted Gross Revenue (after refunds, chargebacks, taxes), not gross. | partner.steamgames.com/doc/gettingstarted/appfee |
| 5 | C1 ranked first | 92,12 EUR up front breaks the 0 EUR rule; file does not flag it. Arithmetic itself correct (100 / 1,0855). | Steamworks appfee |
| 6 | C2 ranked second | No paid demand signal, ToS unchecked, partial gap. Rule 3 says such a candidate ranks lower; file does not show why C2 beats C4 or C6. | Internal inconsistency |
| 7 | C2 gap "partial" | Understated. PUBG Lookup already keeps matches free via favourites. PUBG FAQ allows storing data, but not to build a competing API or impersonate the official one; file omits this. | developer.pubg.com/faq (search result) |
| 8 | C1 named "PUBG-specific" | PUBG name and logo rules never checked. | none |
| 9 | C1 testable on Linux | Only sensitivity math and logging; whether the 3D part can be built and tested without a GPU is not addressed. | none |
| 10 | Sales counts 2 728 / 3 897 / 1 088 | Arithmetic correct, but VAT basis not stated (target is VAT 0, EU Steam prices may include VAT, so counts may be low). C2 ignores Overwolf's 20 to 30 % share. | own calculation |
| 11 | International sources | "(no Finnish source found)" note missing next to individual claims. | RULES.md |

## Could not verify

Aim Master 41 reviews; Aim Trainer price 1,99 / 1,19 USD and auto-import list; KovaaK's price (search says 9,99 USD, missing from file); PUBG commercial use and name use (API ToS text not found); 14-day retention and 10 requests/min (consistent with search text, very likely right); telemetry delay; whether op.gg or pubg.report keep matches over 14 days; Overwolf figures, Digital Trends prices, SteamDB tag, Twitch 64 % and 80/20, Discord Premium Apps regions; Steam 30 % (single blog); Lemon Squeezy fee.

## Verdict

FAIL. No candidate's gap survives the free-competitor check: C1 is contradicted by a free PUBG sensitivity converter and by Aim Trainer Pro's own PUBG support; C2 is partly closed by PUBG Lookup's free favourites, and op.gg and pubg.report were not checked; C3 to C6 have no verified gap or demand.
