# Check report: 1-vertailu.md (checker 1 of 2)

About 60 claims, 9 sources opened (5 GitHub pages, 4 searches). artificialintelligenceact.eu unreachable.

## Errors
1. Line 7: says MuseTalk has a different (restrictive) licence. Wrong: MuseTalk code MIT, "no limitation for both academic and commercial usage", weights "for any purpose, even commercially"; only HDTF owner note. Only Wav2Lip is non-commercial. (github.com/TMElyralab/MuseTalk)
2. Line 9: "D-ID Build" label wrong; 81 USD is 0,45 x 180, not a plan. API Build is personal use only; production starts at API Launch (0,39 USD per streaming minute; Scale 0,35). Sentence garbled. (toolcolumn.com, search result)
3. GPU 0,90 - 3,02 (line 9) vs 0,90 - 3,00 (table row E): should be 3,02.
4. Tavus: 0,37 / 0,32 may be outdated; trackers report 0,35 / 0,31 / 0,26 (Builder / Growth / Business) from 2026-06-24; file mixes two price lists without saying so. (tavus.io/pricing; usagepricing.com/blueprint/tavus)
5. Simli 0,05 USD/min pay-as-you-go: no support. Hobby 10 USD/mo for 1 000 min (0,01/min, 1,80 USD per 3 h); free 50 min/mo. (techyorker.com/products/simli)
6. Simli 1,62 USD per 3 h is marginal cost; requires Scale plan 249 USD/month.
7. L4/A10G "akin to RTX 3090" unsupported; no L4 or A10G FPS figures; real-time on L4 not shown.
8. "Disclosure must be shown the whole stream": not supported; Art. 50(5) says at the latest at first interaction or exposure (checker's own knowledge, unverified).
9. Art. 50 description incomplete: Art. 50(1) (people interacting with AI must be told) is more relevant; a fictional face may not be a deep fake; artistic exception in 50(4). Use EUR-Lex Finnish text. (unverified)
10. GPU.ai 0,30 USD/h source missing from Sources list.
11. HeyGen source title and link mismatch; official page developers.heygen.com/docs/pricing.md. Price 0,05 USD/s correct, 720p only.

## Confirmed
HeyGen 0,05 USD/s (540 USD / 180 min); LiveTalking Apache-2.0, WebRTC/RTMP/virtual camera, FPS table, 25 fps real-time threshold, watermark rule for Bilibili/WeChat/Douyin, paid commercial edition; MuseTalk MIT and commercial weights, 30 fps+ on V100, RTX 3050 Ti demo; Wav2Lip non-commercial; SadTalker Apache 2.0; Simli Scale 249 USD / 27 500 min; D-ID 0,35 (Scale), 0,39 (Launch); all multiplications correct.

## Could not verify
LivePortrait InsightFace restriction; Tavus 600 ms; D-ID 0,45; Activepieces 0,59; HeyGen LiveAvatar; Part C absence claim and Streamlabs Co-host Browser Source; Kick 2026 consent sentence; YouTube rule; Art. 50 wording and Traficom; cloud GPU prices; Afterlife, Streamhub, Synthesia, Anam.

## Summary fairness
"Kustannus ei ole este" not supported: HeyGen 540 USD and Tavus 47 - 67 USD per stream; open-model figure is GPU only, excludes speech recognition, language model, voice, setup and idle hours.

## Verdict
FAIL. (a) Cheapest legal option: LiveTalking + MuseTalk, GPU only 0,90 - 3,02 USD per 3 h (third-party prices). (b) Biggest unknown: real-time on rented L4/A10G with Finnish speech and full chain cost; HDTF terms.
