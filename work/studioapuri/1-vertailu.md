# Studioapuri, vaihe 1: reaaliaikaisen puhuvan avatarin vertailu

Päivä: 2026-12-16. Hintoja ja lisenssejä ei ole vielä varmistettu viralliselta hinnastosivulta, jos merkintä on "hakutulos". Kaikki hinnat ovat USD, koska EUR-kurssia ei haettu.

## Vastaus ensin

- Reaaliaikainen puhuva avatar on tehtävissä, ja halvin vaihtoehto on avoimen lähdekoodin malli pilvi- tai omalla GPU:lla. Ainoa lähde, joka kertoo suoraan OBS-yhteensopivan ulostulon (WebRTC, RTMP, virtuaalikamera), on LiveTalking-projekti (sivu avattu). Sen kuvan lähteistä kaksi (Wav2Lip, MuseTalk) on eri lisenssissä, joten kaupallinen käyttö vaatii mallin valinnan tarkasti.
- Valmiit palvelut: HeyGen Avatar Realtime on 3,00 USD/min (0,05 USD/s, virallinen dokumentaatio, hakutulos, koska sivu ei avautunut). Koko 3 tunnin näkyvä striimi maksaisi siis 540 USD. Tavus, D-ID ja Simli ovat 0,009 - 0,45 USD/min, mutta niiden reaaliaikaisen tuotteen ehdot ja viive eivät ole varmistettuja. Simlin hinta on alhaisin, mutta lähde on hakemisto.
- Kustannus, joka kattaisi tilauksen: palveluina 1,62 - 81 USD per 3 h striimi (Simli-Scale ... D-ID Build). Avoimella mallilla GPU-vuokra on noin 0,90 - 3,02 USD per 3 h, jos käytetään pilvi-GPU:ta. Hinnat ovat kolmannen osapuolen tietoja, ei virallisia.
- Suomalaisia lähteitä ei löytynyt yhteenkään vaihtoehtoon. Suomen huuliliikettä ei ole testattu missään lähteessä.
- Päätelmä: kustannus ei ole este. Suurin riski on laatu (suomen huuliliike, uncanny valley) ja se, ettei yhdessäkään lähteessä ole mitattu viivettä millisekunteina Suomen-kielisellä puheella.

## Taulukko: vaihtoehdot

Lyhenteet: "ei löytynyt" = haku ei tuottanut lähdettä. Lähdemerkinnät ovat rivin jälkeisissä kohdissa.

| Vaihtoehto | Hinta | Viive | Läpinäkyvä tausta / OBS-syöte | Suomen huuliliike | Oma tai generoitu kasvo | Lisenssi, kaupallinen käyttö | 3 h striimi (180 min) | 54 min puhetta (30 %) |
|---|---|---|---|---|---|---|---|---|
| HeyGen Avatar Realtime (A) | 0,05 USD/s = 3,00 USD/min (hakutulos, dokumentaatio) | ei löytynyt (ei mitään ms-lukua) | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt (ehdot eivät avautuneet) | 540,00 USD | 162,00 USD (vain jos laskutus olisi puheen mukaan, ei tuettu) |
| Tavus CVI (B) | 0,37 USD/min (tavus.io-hinnasto hakutuloksena), kolmannen osapuolen taulukko 0,26 - 0,35 USD/min | ~600 ms, valmistajan oma väite (hakutulos) | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | 66,60 USD (0,37) tai 46,80 - 63,00 USD (0,26 - 0,35) | 19,98 USD (0,37) tai 14,04 - 18,90 USD (0,26 - 0,35) |
| D-ID streaming (C) | 0,35 - 0,45 USD/min (kolmannen osapuolen taulukko, vuosisopimushinnat) | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | 63,00 - 81,00 USD | 18,90 - 24,30 USD |
| Simli (D) | 0,009 USD/min Scale-paketissa (hakemisto), 0,05 USD/min pay-as-you-go (hakemisto) | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | 1,62 USD (0,009) tai 9,00 USD (0,05) | 0,49 USD (0,009) tai 2,70 USD (0,05) |
| Synthesia | ei löytynyt reaaliaikaista hintaa | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei laskettu | ei laskettu |
| Anam | ei löytynyt hintaa | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei laskettu | ei laskettu |
| LiveTalking + MuseTalk (E) | Ilmainen lähdekoodi, GPU-kustannus erikseen (ks. alla) | Ei ms-lukua; FPS: 42 - 72 FPS (sivu avattu) | Kyllä: WebRTC, RTMP, virtuaalikamera (sivu avattu) | ei löytynyt | ei löytynyt; kasvon lisenssi omalla vastuulla | Koodi Apache-2.0; MuseTalk-mallin ehdot: avoin, HDTF-lisenssi vaatii selvityksen (sivu avattu) | GPU: 0,90 - 3,00 USD (ks. alla) | GPU: sama, koska GPU vuokrataan kellon mukaan (ks. alla) |
| LiveTalking + Wav2Lip (F) | Sama kuin E | Sama kuin E (sivu avattu) | Kyllä (sama projekti) | ei löytynyt | ei löytynyt | EI kaupalliseen käyttöön: "any form of commercial use is strictly prohibited" (sivu avattu) | Sama kuin E | Sama kuin E |
| LivePortrait (G) | Ilmainen | Ei nopeusarvoa sivulla | ei löytynyt | ei löytynyt | ei löytynyt | MIT-koodi, mutta InsightFace-mallit vain ei-kaupalliseen tutkimukseen; kaupallisessa käytössä ne pitää korvata (sivu avattu) | GPU-kustannus | GPU-kustannus |
| SadTalker (H) | Ilmainen | Ei reaaliaikaväitettä (sivu avattu) | ei löytynyt | ei löytynyt | ei löytynyt | Apache 2.0 (sivu avattu: "removed the non-commercial restriction") | GPU-kustannus | GPU-kustannus |

Huomio: sarakkeet "3 h striimi" ja "54 min" lasketaan vain hintojen perusteella. Palveluissa ei ole vahvistettu, laskutetaanko koko istunto (180 min) vai vain puhe (54 min). HeyGen-lähde puhuu istunnon kestosta, joten 180 min on se luku, joka on tuettu. Päätelmä: 54 min -sarake on vain vertailu eikä todennäköinen laskutus.

## Laskut

Kaikki laskut ovat USD. Jokainen luku on hinta kertaa minuutit.

- HeyGen: 3,00 USD/min x 180 min = 540,00 USD. 3,00 x 54 = 162,00 USD. Lähde: HeyGen-dokumentaatio (hakutulos).
- Tavus: 0,37 x 180 = 66,60 USD. 0,37 x 54 = 19,98 USD. Kolmannen osapuolen 0,26 x 180 = 46,80 USD; 0,35 x 180 = 63,00 USD. 0,26 x 54 = 14,04 USD; 0,35 x 54 = 18,90 USD. Lähde: tavus.io/pricing (hakutulos) ja usagepricing/eesel-tracker (hakutulos).
- D-ID: 0,45 x 180 = 81,00 USD; 0,35 x 180 = 63,00 USD. 0,45 x 54 = 24,30 USD; 0,35 x 54 = 18,90 USD. Lähde: kolmannen osapuolen taulukko (hakutulos).
- Simli: 0,009 x 180 = 1,62 USD; 0,009 x 54 = 0,49 USD. 0,05 x 180 = 9,00 USD; 0,05 x 54 = 2,70 USD. Lähde: hakemistot (hakutulos).
- Pilvi-GPU, 3 h = 180 min = 3 tuntia: L4 0,44 USD/h x 3 = 1,32 USD; L4 0,80 x 3 = 2,40 USD; L4 halvin 0,30 x 3 = 0,90 USD (GPU.ai, varasto ei varmistettu). A10G 1,00 x 3 = 3,00 USD; g5.xlarge 1,006 x 3 = 3,02 USD. Lähteet: Jarvislabs (hakutulos, helmikuu 2026), GetDeploying (hakutulos, päivitys marraskuu 2026), Spheron (hakutulos) ja AWS g5 (hakutulos, ei virallinen sivu).
- Päätelmä: ilman palveluista ja avoimen lähdekoodin mallista puuttuvia osia (puhe-tekstiksi, kieli-malli, ääni) kustannus on suurempi. Niitä ei laskettu tähän vaiheeseen.

## Osa A: maksulliset reaaliaikaiset avatar-palvelut

- HeyGen: Virallinen kehittäjädokumentaatio ilmoittaa Avatar Realtime -istunnon hinnaksi 0,05 USD/s (self-serve), 720p vain (hakutulos, developers.heygen.com ei avautunut). HeyGen LiveAvatar on erillinen tuote (hakutulos, help.heygen.com).
- Tavus: CVI-ylitys 0,37 USD/min ja 0,32 USD/min korkeammalla tasolla, 30 s minimi ja 6 s pyöristys (hakutulos, tavus.io/pricing ei avautunut). Viive "alle 600 ms" on Tavus-blogin väite (hakutulos).
- D-ID: Hinnat 0,35 - 0,45 USD/min ovat kolmannen osapuolen taulukon (hakutulos). Activepieces mainitsee 0,59 USD per valmis minuutti, joka vaikuttaa offline-videoon (hakutulos). D-ID sanoo itse hinnaston lähteeksi d-id.com/pricing/api, jota ei avattu.
- Simli: Scale-paketti 249 USD/kk sisältää 27 500 min, 0,009 USD/min, 50 rinnakkaista (hakemisto, hakutulos). Simlin oma hinnasto ei avautunut (simli.ai ei ratkennut).
- Synthesia ja Anam: Hakutuloksissa ei löytynyt reaaliaikaista hintaa tai viiveitä.
- Yleinen havainto (hakutulos, HeyGen-vertailu): Simli, Anam ja LemonSlice renderöivät kasvon, ja puhe, kielimalli ja ääni maksetaan erikseen.

## Osa B: avoimen lähdekoodin mallit

- LiveTalking (Apache-2.0, sivu avattu): Tukee WebRTC-, RTMP- ja virtuaalikamera-ulostuloa. FPS-luvut: wav2lip256 RTX 3060 60 FPS, RTX 3080Ti 120 FPS; musetalk RTX 3080Ti 42 FPS, RTX 3090 45 FPS, RTX 4090 72 FPS. Reaaliajan raja on 25 FPS sekä inferenssi että lopullinen striimi (sivu avattu). VRAM ei ole sivulla. Lisenssiehto: videot, jotka julkaistaan Bilibili-, WeChat- ja Douyin-alustoilla, pitää merkitä LiveTalking-vesileimalla (sivu avattu). Kaupallinen maksullinen versio on olemassa (sivu avattu).
- MuseTalk (MIT, sivu avattu): Koodi sallii kaupallisen käytön. Mallipainot "available for any purpose, even commercially", mutta malli on koulutettu HDTF- ja yksityisellä aineistolla, ja sivu pyytää ottamaan yhteyttä HDTF-omistajaan kaupallisissa asioissa. README: "30fps+ on an NVIDIA Tesla V100" (sivu avattu). Demo testattiin RTX 3050 Ti Laptop 4 GB VRAM -koneella, 8 s video kesti noin 5 min fp16 (sivu avattu), eli ei reaaliaikainen.
- Wav2Lip (sivu avattu): Lisenssi ei ole MIT. Sivu: "This repository can only be used for personal/research/non-commercial purposes." Malli on koulutettu LRS2-aineistolla, ja "any form of commercial use is strictly prohibited". Kaupallinen versio tarjotaan Sync Labsin kautta. Tästä seuraa, että Wav2Lip-pohjainen ratkaisu ei käy kaupalliseen striimipalveluun.
- LivePortrait (MIT, sivu avattu): Koodi MIT, mutta InsightFace-tunnistusmallit "for non-commercial research purposes only". Sivu neuvoo korvaamaan ne kaupallisessa käytössä. Nopeutta ei ole sivulla (speed.md ei sisältynyt). Ei reaaliaikaväitettä.
- SadTalker (Apache 2.0, sivu avattu): Sivu kertoo, että ei-kaupallinen rajoitus on poistettu. Ei nopeus- tai VRAM-tietoa. Ei reaaliaikaväitettä.
- Pilvi vs. oma PC: Päätelmä: LiveTalkingin FPS-luvut koskevat kuluttaja-GPU:ta (RTX 3060 - 4090). Pilvi-GPU ei vaadi striimaajan konetta, mutta viivettä ei ole mitattu. Vuokrattava GPU (L4 tai A10G, 24 GB) on sukua RTX 3090:lle, joten FPS-luvut ovat suuntaa antavia (Päätelmä).
- Suomen huuliliike: Ei lähdettä yhdellekään mallille (ei löytynyt). LiveTalkingin ja MuseTalkin koulutusaineisto on englanninkielinen tai yleinen (sivu avattu, HDTF). Päätelmä: suomen huuliliike on testattava itse.

## Osa C: onko olemassa tuotetta, jossa tekoäly esiintyy ihmismäisenä vieraana tai toisena kamerana

Ei löytynyt tuotetta, jossa AI esiintyy ihmismäisenä vieraana toisessa kamerakuvassa. Streamlabsin Intelligent Streaming Agent (Streamlabs Desktop) lisää avatarin Co-host Browser Source -lähteenä, ja se voi olla 2D- tai 3D-hahmo; 3D-vaihtoehto on mainostettu "more human-like companion" -hahmona (hakutulos, streamlabs.com ja NVIDIA-blogi). Se on siis overlay-tyyppinen hahmo, ei toinen kamera. Wondershare Virbo tarjoaa virtuaalisia striimaajia kirjastosta, ja Stream Buddy on puhe- ja tekstikumppani ilman kuvaa (hakutulos). Suomalainen Afterlife tekee tekoälyavatareita julkisuuden henkilöille, mutta se ei ole striimikumppani (hakutulos, yrittajat.fi, ei suomalaista lähdettä teknologian osalta). Arvio ärsytyksestä: yksi arvostelu kuvaa Streamlabsin hahmoa sanoin "they seriously unsettle me" (hakutulos, gamesradar-otsikko).

## Osa D: riskit

- Suomen huuliliike: ei testattu missään lähteessä (ei löytynyt).
- Uncanny valley: Streamlabs-arvostelun otsikko kuvaa hahmoa epämiellyttäväksi (hakutulos, gamesradar). Streamhub-blogissa (suomeksi) mainitaan riski, että valmiit AI-mallit näyttävät geneerisiltä (hakutulos).
- Avoimuusvelvoite Kick: Kickin ohjeen mukaan realistinen AI-sisältö pitää ilmoittaa striimin otsikossa tai ruudulla (hakutulos, NY AG -raportti, joka lainaa Kickin ohjetta syksy 2025). Vuoden 2026 versio vaatii suostumuksen ja selkeän ilmoituksen, kun sisältö jäljittelee todellisuutta (hakutulos). Kick-ohje itse ei avautunut. Ei suomalaista lähdettä.
- Avoimuusvelvoite YouTube: YouTube vaatii ilmoittamaan realistisen synteettisen sisällön (hakutulos, support.google.com/youtube/answer/14328491). Sivu ei avautunut, joten live-striimien käsittelyä ei varmistettu.
- EU:n tekoälysäädös, artikla 50: käyttöönottajan on ilmoitettava syväväärennökseksi katsottavasta kuva-, ääni- tai videosisällöstä, että se on keinotekoisesti tuotettu (hakutulos, artificialintelligenceact.eu/fi/article/50). Suomessa valvoo Traficom (hakutulos, traficom.fi, ei avautunut). Päätelmä: ilmoitus pitää antaa koko striimin ajan, ei vain kerran.
- Oikeudet kasvoon ja ääneen: ei tutkittu tässä vaiheessa (ei lähdettä). Yksityisyys ja henkilötiedot: ei tutkittu.
- Viive: ei mitattu Suomen kielellä. Tavusin 600 ms on valmistajan väite (hakutulos). Keskustelu, jossa vastaus viivästyy, voi tuntua kömpelöltä. Päätelmä: kahden sekunnin viive on todennäköisesti liian pitkä (Päätelmä, ei lähdettä).

## Aukot

- developers.heygen.com, tavus.io, simli.ai, support.google.com, blog.youtube, traficom.fi, runpod.io ja aws.amazon.com eivät ratkenneet tässä ympäristössä. Hinnat ja ehdot ovat hakutuloksista. Ne pitää tarkistaa virallisilta sivuilta ennen päätöstä.
- Mikään lähde ei kerro viivettä millisekunteina palveluille HeyGen, D-ID tai Simli.
- Läpinäkyvä tausta ja OBS-yhteensopivuus on varmistettu vain LiveTalkingille.
- Suomen huuliliikettä ei ole testattu yhdessäkään vaihtoehdossa.
- Kaupallisen käytön ehdot palveluille (HeyGen, Tavus, D-ID, Simli) eivät avautuneet.
- Oma kasvo ja mukautettu hahmo: ei varmistettu yhdessäkään palvelussa.
- Pilvi-GPU: ei virallista hintaa. Kaikki GPU-hinnat ovat kolmannen osapuolen lähteitä.
- VRAM-vaatimuksia ei löytynyt yhdeltäkään avoimelta mallilta virallisella sivulla (LiveTalking, MuseTalk: 4 GB testattu demossa).
- EUR-kurssi ja ALV puuttuvat.
- Kick-ohjeen ja YouTube-ohjeen alkuperäiset tekstit eivät avautuneet.
- Oikeudet kasvoon ja ääneen, yksityisyys, Finnish-yksityisyyslaki: ei tutkittu.
- Ei suomalaisia lähteitä hinnoille, viiveille, lisensseille tai pilvi-GPU:lle.

## Sources
1. HeyGen developer pricing, Avatar Realtime $0.05/s (hakutulos) https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained (accessed 2026-12-16)
2. HeyGen API pricing, G2 guide (hakutulos) https://www.g2.com/articles/heygen-api-pricing (accessed 2026-12-16)
3. Tavus pricing (hakutulos, sivu ei avautunut) https://tavus.io/pricing (accessed 2026-12-16)
4. Tavus conversational video AI cost comparison, 600 ms claim (hakutulos) https://tavus.io/blog/conversational-video-ai-cost-comparison (accessed 2026-12-16)
5. Tavus pricing tracker, eesel (hakutulos) https://www.eesel.ai/blog/en/tavus-pricing.md (accessed 2026-12-16)
6. D-ID pricing 2026, Activepieces (hakutulos) https://www.activepieces.com/blog/d-id-pricing-2026-every-plan-cost-and-limit (accessed 2026-12-16)
7. D-ID pricing 2026, Creatify (hakutulos) https://creatify.ai/blog/d-id-pricing-(2026)-plans-credits-and-what-you-ll-actually-pay (accessed 2026-12-16)
8. Simli pricing directory, Scale plan (hakutulos) https://mystrika.com/directory/business-softwares/simli (accessed 2026-12-16)
9. Real-time talking avatars compared, Stork (hakutulos) https://www.stork.ai/blog/real-time-talking-avatars-compared.md (accessed 2026-12-16)
10. LiveTalking, GitHub (sivu avattu) https://github.com/lipku/LiveTalking (accessed 2026-12-16)
11. MuseTalk, GitHub (sivu avattu) https://github.com/TMElyralab/MuseTalk (accessed 2026-12-16)
12. Wav2Lip, GitHub (sivu avattu) https://github.com/Rudrabha/Wav2Lip (accessed 2026-12-16)
13. LivePortrait, GitHub (sivu avattu) https://github.com/KwaiVGI/LivePortrait (accessed 2026-12-16)
14. LivePortrait LICENSE, raw (sivu avattu) https://raw.githubusercontent.com/KwaiVGI/LivePortrait/main/LICENSE (accessed 2026-12-16)
15. SadTalker, GitHub (sivu avattu) https://github.com/OpenTalker/SadTalker (accessed 2026-12-16)
16. Jarvislabs L4 price (hakutulos) https://jarvislabs.ai/blog/l4-gpu-price (accessed 2026-12-16)
17. GetDeploying A10G and L4 (hakutulos) https://getdeploying.com/gpus/nvidia-a10g (accessed 2026-12-16)
18. Spheron A10G vs T4 (hakutulos) https://www.spheron.network/blog/nvidia-a10g-vs-t4-cheapest-gpu-for-small-model-inference-2026/ (accessed 2026-12-16)
19. Streamlabs Intelligent Streaming Agent (hakutulos) https://streamlabs.com/content-hub/post/introducing-streamlabs-new-intelligent-streaming-assistant-in-collaboration-with-nvidia-and-inworld-ai (accessed 2026-12-16)
20. Kick policy, NY AG report, 2025 Q4 (hakutulos) https://ag.ny.gov/sites/default/files/social-media-policy-report/2025-q4-kick-streaming-pty-ltd-policy.pdf (accessed 2026-12-16)
21. YouTube, disclosing GenAI content (hakutulos, sivu ei avautunut) https://support.google.com/youtube/answer/14328491?hl=en (accessed 2026-12-16)
22. EU AI Act article 50, suomeksi (hakutulos) https://artificialintelligenceact.eu/fi/article/50/ (accessed 2026-12-16)
23. Traficom, AI transparency guidance (hakutulos, sivu ei avautunut) https://traficom.fi/en/news/more-transparency-now-required-when-ai-used-traficom-published-guidance-new-obligations (accessed 2026-12-16)
24. Streamhub, AI avatars in streaming (suomeksi, hakutulos) https://streamhub.world/fi/streamer-blog/streaming/1558-the-rise-of-ai-in-streaming-virtual-avatars-content-generation-and-more/ (accessed 2026-12-16)
25. Yrittajat, Afterlife AI-avatarit (suomeksi, hakutulos) https://www.yrittajat.fi/uutiset/teknologiayritys-haluaa-valloittaa-maailman-tekoalyavatareilla-suomalaisjulkkisten-virtuaaliversiot-ovat-vasta-alku/ (accessed 2026-12-16)

## Gaps
- Ei viiveitä millisekunteina HeyGen-, D-ID- tai Simli-palveluille.
- Ei läpinäkyvän taustan tai OBS-syötteen vahvistusta palveluille (HeyGen, Tavus, D-ID, Simli).
- Ei kaupallisen jälleenmyynnin tai striimilähetysten ehtoja palveluille.
- Ei oman kasvon tai mukautetun hahmon ehtoja.
- Suomen huuliliike: ei lähdettä eikä testiä yhdellekään vaihtoehdolle.
- VRAM-vaatimukset avoimille malleille puuttuvat virallisilta sivuilta.
- Pilvi-GPU: ei virallista hintasivua (RunPod, AWS ei avautunut). Hinnat ovat kolmannen osapuolen.
- EUR-muunnos ja ALV puuttuvat.
- Kick-ohjeen ja YouTube-ohjeen alkuperäiset tekstit eivät avautuneet.
- Oikeudet kasvoon ja ääneen, yksityisyys: ei tutkittu.
- Ei suomalaista lähdettä hinnoille, viiveille, lisensseille tai GPU-hinnoille.
