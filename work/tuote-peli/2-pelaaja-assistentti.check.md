# Check report: 2-pelaaja-assistentti.md

Checker 2 of 2 (last). About 40 claims, 14 sources. Opened: GitHub (Open-LLM-VTuber). Others via search summaries; streamlabs.com, socialmediatoday.com, support.riotgames.com unreachable.

## Errors
| # | Claim | Problem | What sources say | Source |
|---|---|---|---|---|
| 1 | Nexi from 45 USD/month | Not supported | Listings conflict: "from 16 $" one-off, 41,80 $/mo, 14,99 $/mo; one says Nexi is free with your own OpenAI and ElevenLabs keys | theresanaiforthat.com/ai/nexi-ai-streamer, ai.g2.com, thedailyworkflow.com |
| 2 | ai_licia from 6,42 USD/month | Not supported | Beta tiers Flex 4,99 GBP/mo (3 streams a week), Unlimited 9,99 GBP/mo | producthunt.com/posts/ai_licia-1, theresanaiforthat.com/ai/ai-licia |
| 3 | Streamlabs agent release status unclear | Resolvable | Shown at CES 2025, Logitech blog 17.9.2025: live and available on Streamlabs Desktop | logitech.com blog 2025-09-17, businesswire |
| 4 | Ultra 1 000 or 5 000 interactions, "sources conflict" | Two tiers confused | Ultra 1 000/mo, Ultra Plus 5 000/mo | streamlabs.com/intelligent-streaming-agent (summary) |
| 5 | Free tier 100 interactions | Implied monthly | 100 interactions, non-resetting | Streamlabs (summary) |
| 6 | Summary "about 1 euro per hour" | Holds only for Inworld chain; currency mixed | Before LLM: Inworld 0,70-0,87 $/h, ElevenLabs 1,10-1,27 $/h | own arithmetic |
| 7 | Monthly totals 41,70 / 52,02 / 76,32 | Cosmetic rounding inconsistency (under 0,40 $) | 41,80 / 52,20 / 76,40 from printed figures | own arithmetic |
| 8 | PC Gamer URL differs between section 7 and source 34 | One is wrong | not checked | pcgamer.com |
| 9 | TikTok "no real-time AI speech" in LIVE | Misstated and overgeneralised | TikTok Shop promotional livestreams bar non-real-time verbal interaction such as AI voices; not a general LIVE ban; dates conflict | socialmediatoday.com 822977, techtimes, ppc.land |
| 10 | "Twitch FAQ says streamer is responsible for own content" | No valid source | none | none |

## Confirmed
Open-LLM-VTuber: MIT (Live2D models excluded), 15,3k stars, 1,9k forks, voice chat, Live2D, interruption, Win/macOS/Linux, no OBS mention. Streamlabs Ultra 27 $/mo or 189 $/yr. gpt-realtime audio 32 / 64 $ per M tokens (token rates unverified). Kick AI labelling 19.3.2026. Riot memory block from 6.10.2026, approved tools until April 2027. Section 6 arithmetic correct; full-3-hour input is an unlabelled worst case, and realtime context re-billing likely makes the estimate low (checker inference).

## Could not verify
Deepgram, Inworld, ElevenLabs prices; gpt-realtime token rates; Twitch CEO quote; YouTube own-voice rule; VRAM figures, Steam, DEF CON, Finnish ministry and Turku sources; Streamlabs 3 % GPU, Fortnite support; Cohost, kudos.tv, AIRI, Amica.

## Verdict
FAIL. Gate A: no (price lists only, no user or sales numbers). Gate B: no (Open-LLM-VTuber and Streamlabs' released agent cover the core). Gap supported by evidence: none; OBS integration, coach mode, easy setup and latency are unverified inferences.
