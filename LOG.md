# LOG

## Current state

The lead keeps this section short and up to date. It is the first thing read at the start of a session.

- Open tasks: studioapuri done, budget spent (2 worker, 2 checker). Decision page work/studioapuri/paatos-1.md: do not build the video avatar now; if continued, voice-only human-like co-host tested on the owner stream (new card). Streamlabs 0 EUR test still open.
- Known: about 10k followers in total, views unknown. Audience is on the owner's own streams (Twitch, YouTube, Kick, Instagram, TikTok; Finnish and English mix), mainly PUBG gameplay; ads allowed there if the product relates to gaming. The owner does not appear in the product itself.
- Waiting on the user: yes/no to allowing network hosts and to free Canva and CapCut test accounts (and which email); seller contact details; delivery method. Not answered yet, so lessons stay untested in the tools.
- Next step: owner decision on paatos-1.md.

## Entries

Newest first. One entry per decision or lesson.

```
### YYYY-MM-DD  <task-slug>  DECISION | LESSON | STATUS
What: <one or two lines>
Why: <one line, with link if any>
Reversible: yes / no
```

### 2026-12-16  studioapuri  STATUS
What: Owner streams with OBS. Streamlabs agent needs Streamlabs Desktop, so the 0 EUR test means installing it for one evening, or trying ai_licia (free trial for 3 streams per one listing; OBS use not verified). Also a point for our idea: the Streamlabs agent does not serve OBS users.
Why: User: "Minulla on obs".
Reversible: yes

### 2026-12-16  studioapuri  STATUS
What: Comparison checked twice; arithmetic verified. Cheapest legal option (LiveTalking + MuseTalk on rented GPU) 3,01-6,91 USD per 3 h stream, 60-138 USD per 20-stream month; HeyGen 540 USD per stream. Real-time on rented GPU and Finnish lip sync unproven; owner PC (RTX 2070 Super) cannot run it. Recommendation: do not build the video avatar now; a voice-only human-like co-host (about 2-4 USD per stream) is the fallback. Lead fixed two wording errors after the last check (not rechecked).
Why: work/studioapuri/paatos-1.md, 1-vertailu.check.md, 1-vertailu.check2.md.
Reversible: yes

### 2026-12-16  studioapuri  LESSON
What: Owner's stream PC has an RTX 2070 Super (8 GB). Local human-looking avatar while gaming is ruled out for the owner: MuseTalk via LiveTalking is measured at 42 fps alone on an RTX 3080 Ti (25 fps needed), the 2070 Super is weaker, and 8 GB VRAM is shared with the game and speech recognition (3-4 GB). Product must run in the cloud if built.
Why: User: "Rtx 2070 super"; LiveTalking FPS table (github.com/lipku/LiveTalking).
Reversible: yes

### 2026-12-16  studioapuri  DECISION
What: Card approved. Goal: find out whether a human-looking co-host avatar can be produced in real time for a live stream profitably (paid avatar services and free open models; price per minute, latency, transparent output, OBS). Done when: checked comparison table and decision page with the cost of one 3-hour stream per option. Budget: 2 worker, 2 checker, 0 EUR.
Why: User: "Kyllä, hyväksyn kortin".
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner idea added: the co-host placed into the streamer's own studio set (many streamers use a studio background). Lead proposed two forms: transparent-background avatar beside the streamer, or a "second camera" guest view in the same studio style. Proposed a new card to check real-time avatar services and open models (price, latency, transparent output, OBS).
Why: User: "Ja usealla striimaajall on studiotausta omassa livessä niin meidän avustajan saisi samaan studioon".
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner proposed the difference: our co-host would be just like any human. Lead split it: human-like behaviour (natural talk, humour, memory, Finnish/English) vs photorealistic human look. Lead's view: behaviour is the stronger difference; a photoreal look raises cost, latency, uncanny-valley and AI disclosure risk (Kick, YouTube, EU AI Act). Asked the owner which one was meant.
Why: User: "Meidän eroasi siinä että meillä se olisi aivan kuin kuka tahansa ihminen".
Reversible: yes

### 2026-12-16  tuote-peli  STATUS
What: Step 3 comparison checked: FAIL. Streamlabs markets talking "when the stream is a little quiet"; ai_licia claims long-term viewer memory. Remaining unverified differences: Finnish/English mixed speech, and an AI voice over merged Twitch/YouTube/Kick chat that works in OBS. Recommendation: owner tests Streamlabs co-host for one evening (0 EUR) before any prototype. Card budget spent.
Why: work/tuote-peli/paatos-3.md, 3-vertailu.check.md.
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner approved using the last worker call for a competitor comparison of v1 features (chat, memory, talks in silences, multistream, Finnish/English) and platform chat APIs, and added 1 checker call to the card (budget now 3 worker, 3 checker, 0 EUR).
Why: User: "Kyllä, tee vertailu ja lisää tarkistus".
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner idea added: commentary mode. Lead's view: possible via official game state integrations (some games only) or a vision model on the stream image (any game, costly, seconds of delay); recommend leaving it out of version 1 to keep scope small (v1: chat, memory, talks in silences, multistream).
Why: User: "Se voisi myös osata selostaa".
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner requirement added: works when multistreaming. Voice goes out with the one stream; chats from all platforms merged, replies name the platform; viewers remembered per platform only; rules follow the strictest platform. Open: official chat read access for TikTok Live and Instagram Live.
Why: User: "Miten kun striimaan useampaan kanavaan samanaikaisesti".
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner requirement added: the co-host must read chat. Logged as a must-have (likely table stakes), chat also feeds the memory; chat must be filtered against trolls steering the voice.
Why: User: "Sen pitää myös osata lukea chattia".
Reversible: yes

### 2026-12-16  tuote-peli  STATUS
What: Owner asked how to make our co-host different. Lead's unverified draft: "channel memory" (remembers viewers, in-jokes, bets, stats across streams), talks only in silences, viewers can steer it, Finnish/English mix, post-match comments from official game APIs. Next: check whether competitors already have these.
Why: work/tuote-peli/3-erottautuminen-luonnos.md. User: "Mieti miten tekisimme omasta erilaisen ja kiinnostavamman".
Reversible: yes

### 2026-12-16  tuote-peli  STATUS
What: Owner's co-host idea checked: FAIL on both gates. Streamlabs (Logitech) released the same idea 9/2025 in Ultra 27 $/mo; ai_licia 4,99 / 9,99 GBP/mo; free Open-LLM-VTuber covers voice and avatar. No user or sales numbers. Cloud running cost 42-152 $/mo per active streamer vs competitor prices 5-27 $/mo. Recommendation: owner trials an existing tool on own stream (0 EUR) before anything is built. Budget used: 2 of 3 worker, 2 of 2 checker.
Why: work/tuote-peli/paatos-2.md, 2-pelaaja-assistentti.check.md.
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Owner proposed the product: an AI co-host avatar beside the streamer's webcam (male or female, selectable modes such as chat or coach) that keeps the stream talking. Lead started step 2 to test it against both gates, running cost per stream hour and platform rules, within the approved card budget.
Why: Owner's own idea; close to KYROBOT's core (voice AI companion).
Reversible: yes

### 2026-12-16  tuote-peli  LESSON
What: Every candidate on any page to the owner starts with a concrete description: what the buyer gets, what it does on screen, an example of an existing product like it, price and where it is sold. No labels like "C1" or "Overwolf app" without that.
Why: User: "Minua nyt häiritsee se että puhut tuotteista mutta et koskaan kerro mistä tuotteesta on kyse".
Reversible: yes

### 2026-12-16  tuote-peli  STATUS
What: Step 1 (wide search) checked: FAIL. No candidate passes both gates; the two conditional ones are not real products (Overwolf app without a function, tabletop RPG tool). Eight rejected to free tools. Recommendation: build nothing yet, open read access to marketplace hosts, then one targeted worker call. Budget used: 1 of 3 worker, 1 of 2 checker.
Why: work/tuote-peli/paatos-1.md, 1-vaihtoehdot.check.md.
Reversible: yes

### 2026-12-16  tuote-peli  LESSON
What: Gate A (paid demand) cannot be judged from search snippets; the network blocks Steam, itch.io, Gumroad, Patreon, Kickstarter and Overwolf. Fix the network before another search round.
Why: Proxy 403 on store.steampowered.com and itch.io, checker fetch failures.
Reversible: yes

### 2026-12-16  tuote-peli  DECISION
What: Card approved. Goal: a digital KYROBOT-branded product for gamers, not tied to one game, with evidence of paid demand and no free tool doing the same; target is first paying buyers, no monthly sum. Done when: decision page with 1-2 candidates, each with a linked paid signal and a documented free-competitor search, checked. Budget: 3 worker, 2 checker, 0 EUR. Replaces tuote-5k.
Why: User: "Kyllä, hyväksyn kortin".
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Owner dropped the 5 000 EUR/month target and said the search fixated on PUBG although gamers play many games. Lead agreed: the briefs were anchored twice (clipping, then PUBG) because the owner streams PUBG, which only says where the ads run, not what the buyers play. Phase 1f closed; new game-agnostic card proposed.
Why: User: "Unohda tuo 5k€ ja sitten takerrut pubgiin vaikka pelaajia on monessa eri pelissä".
Reversible: yes

### 2026-12-16  tuote-5k  LESSON
What: Do not narrow a search brief to the owner's own game or to the owner's example. The owner's channel is the ad channel, not the market definition.
Why: Two anchored briefs in phase 1f.
Reversible: yes

### 2026-12-16  tuote-5k  STATUS
What: Demand-first search checked: FAIL, 11 errors, no candidate's gap survives the free-competitor check (C1 aim trainer: free PUBG sensitivity converters exist and Steam fee breaks 0 EUR; C2 match archive: PUBG Lookup keeps matches free). Recommendation: build neither, run the audience poll. Budget used: 2 of 3 worker, 2 of 2 checker.
Why: work/tuote-5k/paatos-1f-2.md, 1f-vaihtoehdot-2.check.md.
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Owner said the search got stuck on clipping and may be looking in the wrong places. Lead agreed: the 1f brief was anchored on clip saving. Started a demand-first search (step 1b, worker 2 of 3 in the 1f budget) in gamer marketplaces (Overwolf, Steam tools, Twitch Extensions, Discord apps, mod sites), player request threads and official game APIs (e.g. PUBG developer API). Audience question stays available as a parallel option.
Why: User: "Nyt jäit kiinni klippaamiseen, on paljon muutakin mitä voisi kehitellä, et ehkä vain osaa etsiä oikeista paikoista".
Reversible: yes

### 2026-12-16  tuote-5k  STATUS
What: Phase 1f stopped after step 1 (1 of 3 worker, 1 of 2 checker, 0 EUR). Options FAIL: Medal already offers free voice clipping ("Medal, clip that"), plus ClipTool and RecordThat, so candidate A's gap is gone. Recommendation: do not build; ask the owner's audience with an open question (draft in kysely-luonnos.md) and build only what they ask for. Rest of the budget kept.
Why: work/tuote-5k/paatos-1f.md, 1f-vaihtoehdot.check.md.
Reversible: yes

### 2026-12-16  tuote-5k  LESSON
What: Six phases of guessing products failed on demand and free copies. Next product ideas should come from the owner's audience (a poll or question), not from desk research.
Why: Phases 1 to 1f.
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Phase 1f card approved: innovative PC gamer tool under the KYROBOT name, budget 3 worker, 2 checker, 0 EUR. Owner will test the tool personally while playing (exception to "owner only approves", agreed by the owner). Step 1 options started.
Why: User: "Kyllä, hyväksyn kortin ja testaan itse".
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Owner rejected KYROBOT merch ("why would anyone buy a KYROBOT shirt") and asked for an innovative product for viewers, who are likely gamers; example given: a small screen that shows the last highlight in slow motion. Lead stopped the 1e fix worker (no files changed; the call counts as used). Phase 1e closed with options file FAIL and unfixed. Phase 1f card proposed: a gaming tool for players, with the KYROBOT voice idea as one hypothesis to test.
Why: User: "Miksi kukaan ostaisi kyrobot-firman paidan. Nyt jotain innovatiivisuutta peliin ...".
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Phase 1e started. Owner streams on Twitch, YouTube, Kick, Instagram and TikTok in mixed Finnish and English, and asked not to fixate on viewer counts. Lead read the answer as go-ahead for the 1e card (3 worker, 2 checker, 0 EUR) and said so to the owner. Analysis shows buyers needed per month instead of assuming viewers.
Why: User: "Twitch, youtube, kick, insta ja tiktok. Fi/en mix, älä takerru liikaa katsojamääriin".
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Owner's audience is on the owner's own streaming account, mainly PUBG gameplay. Owner can advertise there, but the product must relate to gaming. Card 1e updated with that constraint plus: no cheats, macros or anything breaking game terms, and no use of PUBG names or art. Waiting for yes, the platform, the audience language and the usual viewer count.
Why: User: "Striimaan omalla tililläni pääasiassa pubg-pelaamista, jossa voin kyllä mainostaa mutta tuotteen/palvelun on liityttävä jotenkin pelaamiseen".
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Pixel-art pack not taken to sale (lead recommendation after the owner's AI objection; files kept as archive). Owner confirmed the KYROBOT brand can be the distribution channel without the owner's face. Open: which accounts hold the ~10k followers and what they follow; phase 1e card proposed.
Why: User: "Voi, KYROBOT-brändi voi olla jakelukanava ilman kasvojani".
Reversible: yes

### 2026-12-16  tuote-5k  LESSON
What: Owner asked why anyone would buy assets an AI can make for free. Lead agreed the objection is strong: anything agents make with no scarce input (audience, data, trust, licence) can be made by the buyer's own AI, and itch.io buyers who pay most can filter out AI-tagged assets. A fully agent-made product needs a moat the buyer cannot copy; the owner's audience is the only one found so far, and the owner does not want to appear.
Why: User: "Miksi kukaan ostaisi näitä jos tekoäly tekee ilmaiseksi".
Reversible: yes

### 2026-12-16  tuote-5k  STATUS
What: Phase 2d pack draft done within budget (1 of 2 worker, 1 checker, 0 EUR). 40 tiles 16x16, 15 colours, preview, LICENSE and README drafts, all code checks pass. Checker FAIL on 6 text items, fixed by the lead without a recheck; 4 weak props redrawn. Checker opinion: thin for 10 USD, a few USD more likely. Shown to the owner for a look; nothing published, no account.
Why: work/tuote-5k/pikselipaketti/ (pack.check.md, lead-notes.md).
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Phase 2d approved: build one pixel-art asset pack here and show it to the owner before any itch.io account step. Budget 2 worker, 1 checker, 0 EUR. Goal is a demand test (10 sales in 4 weeks), not 5 000 EUR/month. Worker writes the spec and texts; the lead runs the code that draws the art (worker cannot run code).
Why: User: "Kyllä, tee pikseligrafiikkapaketti".
Reversible: yes

### 2026-12-16  tuote-5k  STATUS
What: Phase 1d done within budget (2 of 3 worker, 2 checker, 0 EUR). Both files FAIL on round 2 with small errors left unfixed and listed (1d-kierros2.check.md); none change the recommendation. Top 2: itch.io pixel-art asset pack, Gumroad PDF/XLSX template. Recommendation: build one pack here first, owner judges it, only then owner verifies on itch.io; treat it as a demand test (10 sales in 4 weeks), not as 5k.
Why: work/tuote-5k/paatos-1d.md.
Reversible: yes

### 2026-12-16  tuote-5k  LESSON
What: The worker cannot run code, so products made by code (images, files) need a code-running helper or the lead. Ask for the product sample before the owner does any hands-on account step.
Why: Phase 1d planning.
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: Phase 1d card approved: global English digital product on an international marketplace, budget 3 worker, 2 checker, 0 EUR. Owner agreed to do a one-time identity, tax and bank verification on the chosen marketplace. Step 1 (options) started.
Why: User: "Kyllä, hyväksyn kortin ja teen vahvistuksen".
Reversible: yes

### 2026-12-16  tuote-5k  DECISION
What: User rejected Finland-only products (B calendar, F data pack): market too small, product must be global. Calendar test dropped. Phase 1d card proposed: global products sold through marketplaces with their own buyer search; open question whether the owner will do a one-time identity and tax verification on a platform.
Why: User: "Ei tule toimimaan pelkästään suomessa liian pienet markkinat, tuote/palvelu pitää olla globaali".
Reversible: yes

### 2026-12-15  tuote-5k  STATUS
What: Phase 1c done within budget (2 of 3 worker, 2 checker, 0 EUR). Options file PASS; practicalities file FAIL with 6 errors left unfixed and listed. Top 2: B printable year calendar PDF, F open data CSV pack. Recommendation: no build toward 5k; a 4 week calendar demand test only if the owner does one hands-on step (open Payhip, upload), else pause tuote-5k.
Why: work/tuote-5k/paatos-1c.md, 1c-vaihtoehdot.check.md, 1c-kierros2.check.md.
Reversible: yes

### 2026-12-15  tuote-5k  LESSON
What: Every sales channel is a third-party platform whose automation terms could not be read here, so a fully hands-off shop is not possible under current rules; at least one owner action is needed to open and fill a shop.
Why: Phase 1c and phase 4 findings.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: Phase 1c card approved: budget 3 worker, 2 checker, 0 EUR. New constraint: product quality must be fully checkable by agents in this sandbox (no tools that forbid automation or block bots). Step 1 (options) started.
Why: User: "Kyllä".
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: Course "Lyhyet somevideot tekoälyllä" stopped. Files stay in work/tuote-5k/kurssi/ as archive. User asked to start developing a new product for the same 5 000 EUR/month goal; phase 1c card proposed.
Why: User: "Kyllä ja aloita uuden kehittäminen". Course could not be tested without a person (see pause entry).
Reversible: yes, files are kept

### 2026-12-15  tuote-5k  DECISION
What: Phase 4 card approved, then paused before any sign up. New personal environment "taitomaatti" created (user approved) with canva.com, www.canva.com, static.canva.com, capcut.com, www.capcut.com. No accounts created.
Why: CapCut Terms of Service (served page, US section, updated 15.4.2026) forbid using "automated scripts or other technologies to ... interact with the Services": https://www.capcut.com/clause/terms-of-service . EU version not seen. Canva answers automated requests with a bot check page (403), its terms could not be read. Driving either tool with a script would break terms or bypass a bot check, so the lead stopped and asked the user.
Reversible: yes, the environment can be deleted in settings

### 2026-12-15  tuote-5k  LESSON
What: Check a service's terms on automation before planning agent tests in it. Tool lessons cannot be tested by agents here; only a person can.
Why: Same as above.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: User gave an email address for the free Canva and CapCut test accounts (address kept out of this repo on purpose). Read as yes to creating the two test accounts. Network change still needs its own approval prompt; phase 4 card proposed, waiting for yes.
Why: User's answer to the phase 3 decision page.
Reversible: yes, accounts can be deleted

### 2026-12-15  tuote-5k  STATUS
What: Phase 3 done within budget (5 worker, 3 checker, 0 EUR). 16 lessons written; round 1 failed 8 of 16, round 2 fixed all but 2 items; lead fixed those 2 by hand (4.1 Tila line, 6.1 step order), not rechecked. Every tool and legal claim is still a search snippet, no step tried in the tools.
Why: work/tuote-5k/kurssi/oppitunnit.check.md, oppitunnit-2.check.md.
Reversible: yes

### 2026-12-15  tuote-5k  LESSON
What: Workers wrote legal and platform rules as facts and left draft lines in learner text. Next briefs must say: label every rule "hyvä käytäntö" or cite it, and keep project notes only under SISÄISET HUOMIOT.
Why: Both phase 3 check rounds.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: Phase 3 card approved: write the remaining 16 lessons as files, budget 5 worker, 3 checker, 0 EUR. Network hosts and test accounts not answered, so not done.
Why: User: "Kyllä, aloita vaihe 3".
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: User approved the course ("Hyväksyn kurssin") after reading the draft. Interpreted as approval of content and direction only; not of selling, publishing, creating accounts or changing network settings, which need separate yes per RULES.md.
Why: User's answer to the phase 2 decision page.
Reversible: yes

### 2026-12-15  tuote-5k  STATUS
What: Phase 2 done within budget (3 worker, 2 checker, 0 EUR). Course draft: 6 modules, 17 lessons, sample lesson, sales page, 15 FAQ, 12 posts. All five files failed round 1, fixed once, not rechecked. Recommendation: do not sell as is; continue only with network hosts allowed and free test accounts, else stop.
Why: Lesson steps were written from search snippets and never tried in the tools. See work/tuote-5k/paatos-2.md.
Reversible: yes

### 2026-12-15  tuote-5k  LESSON
What: Law requires seller name, address, email and a withdrawal route for consumer sales, so "no contact at all" is not possible. Free plans of ElevenLabs (no commercial licence), CapCut (only assets labeled Commercial Use) and Canva (limits) restrict business use. A how-to course cannot be verified without someone using the tools; this environment blocks the tool sites.
Why: Phase 2 checker reports.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: Phase 2 approved: draft course as files only, budget 3 worker, 2 checker, 0 EUR. The user has NOT approved the course itself; he decides after seeing the draft.
Why: User: "Kyllä, aloita vaihe 2" after saying he had not seen the course.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: User: about 10k followers, views unknown, user must not appear in the course. Course must be made with AI voice and visuals or text only.
Why: User's answers to the phase 1b open questions.
Reversible: yes

### 2026-12-15  tuote-5k  STATUS
What: Phase 1b done within budget (3 worker, 2 checker, 0 EUR). No option passed all constraints with verified sources. Recommended: Finnish self-study short video course, 149 EUR VAT 0, 34 sales/month, FAQ-only support.
Why: Fewest sales needed, matches the user's content work. See work/tuote-5k/paatos-1b.md.
Reversible: yes

### 2026-12-15  tuote-5k  LESSON
What: Worker briefs must state that answering customer messages is customer contact and must test every option against the money limit. The worker missed both until the checker flagged them. Network still blocks page fetches, so all phase 1b sources are search snippets.
Why: Phase 1b checker reports.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: Phase 1b card approved: 3 options of self-serve products, decision page, checker recomputes all numbers. Budget 3 worker, 2 checker, 0 EUR. Money for tools and ads: 0 EUR. No standing approval: user approves every outward action one by one.
Why: User's answer.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: User rejected the Tekla/Revit quantity takeoff recommendation. New constraints: no construction, no customer contact, fully agent run, user only approves, company assumed founded.
Why: User's answer to the decision page.
Reversible: yes

### 2026-12-15  tuote-5k  STATUS
What: Phase 1 done within budget (3 worker, 2 checker, 0 EUR). Both research files failed round 1 checks, were fixed once, not rechecked. Recommendation: Tekla/Revit quantity takeoff, sold as a service first.
Why: Only option combining B2B pricing (17 to 34 customers) with the founder's own skills. See work/tuote-5k/paatos.md.
Reversible: yes

### 2026-12-15  tuote-5k  LESSON
What: This environment blocks page fetches to most hosts (vero.fi, prh.fi, tekla.com, stripe.com etc.); worker and checker could only use search snippets, so authority facts stay unverified. Haiku worker made arithmetic inconsistencies between price lines and tables; ask the checker to recompute every table.
Why: Checker reports round 1.
Reversible: yes

### 2026-12-15  tuote-5k  DECISION
What: Task card approved. Goal: one product that can reach 5 000 EUR/month revenue (VAT 0) by 2027-06-15. Done when: one page decision with 3 options compared and one recommended, numbers checked by checker. Budget: 3 worker, 2 checker, 0 EUR. Product does not have to be the voice companion.
Why: User approved the card and answered: revenue VAT 0, half a year, other products allowed.
Reversible: yes

### 2026-12-15  setup  DECISION
What: Team serves KYROBOT and content production. Finnish sources first, international only when no Finnish source exists, and marked as such.
Why: User's answer to the role question.
Reversible: yes

### 2026-12-15  setup  DECISION
What: Set up lead, worker (haiku) and checker (sonnet) subagents with RULES.md and LOG.md. Worker outputs go to work/<task-slug>/.
Why: User asked for a minimal multi-agent setup with a cheaper worker model and a separate fact checker.
Reversible: yes, delete CLAUDE.md, RULES.md, LOG.md, work/ and .claude/agents/.
