# Check report: 3-vertailu.md

Checker 3 of 3 (last). About 30 claims, 14 sources, 11 searches. dev.twitch.tv, developers.google.com, Streamlabs, Cohost, kudos.tv and Kick docs not opened.

## Errors
| # | Claim | Problem | Source says | Source |
|---|---|---|---|---|
| 1 | Streamlabs feature (3) "ei tietoa", and conclusion "no product talks in silence" | Most important. Streamlabs markets the co-host as helping "get the conversation going when the stream is a little quiet by commenting on in-game events and chat activity". Mechanism unknown (quiet chat, game or voice). | as quoted; PC Gamer repeats it | streamlabs.com content-hub post (Nvidia, Inworld); pcgamer.com |
| 2 | Conclusion 1 "ainoa ominaisuus" | Contradicts item 2 (Finnish also not found) | | the file |
| 3 | Nexi Auto Mode answers every chat message | Only messages from authorized users; replies are text via StreamElements bot | | ai.g2.com Nexi; help.kudos.tv/article/632 |
| 4 | Kick chat.message.sent webhook | Probably right, weak sources (docs.rs, a mirror host). Official repo github.com/KickEngineering/KickDevDocs not used | | github.com/KickEngineering/KickDevDocs |
| 5 | Twitch 24-hour storage rule "still in force" | Forum source only, disputed; OAuth users treated differently; chat logs may be kept as necessary for the service | | discuss.dev.twitch.tv 63884; legal.twitch.com developer agreement |

## Could not verify
Finnish support in any competitor (no language lists found: "no information", not "missing"); ai_licia cross-platform and long-term viewer memory (several listings, secondary); Cohost claims (snippet only); Streamlabs Multichat platforms; Twitch EventSub scope; YouTube 30-day deletion and 4.5.2026 change; TikTok no official API; Instagram live_comments scope; Kick token and guideline details; Restream, Upstream, Tenra, kudos.tv, TASC cells; prices. Confirmed: Streamlabs agent runs in Streamlabs Desktop; YouTube liveChatMessages.list 5 units, 10 000 units/day default.

## Verdict
FAIL. (a) No feature is shown missing from all competitors: (3) possibly marketed by Streamlabs; (5) no information. (b) Official APIs: Twitch, YouTube, Kick (webhook, community sources); Instagram own account only during live; TikTok none confirmed.
