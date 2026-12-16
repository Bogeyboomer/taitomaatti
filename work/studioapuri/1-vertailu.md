# Studioapuri, vaihe 1: reaaliaikaisen puhuvan avatarin vertailu

Päivä: 2026-12-16. Kierros 2 (korjaus tarkistajan raportin mukaan). Hintoja ja lisenssejä ei ole vahvistettu viralliselta hinnastosivulta, jos merkintä on "hakutulos". Kaikki hinnat ovat USD, koska EUR-kurssia ei haettu. Kaikki hinnat ovat kansainvälisistä lähteistä, joten jokaisen hinnan kohdalla ei ole suomalaista lähdettä (ei suomalaista lähdettä).

## Vastaus ensin

- Reaaliaikainen puhuva avatar on mahdollinen kahdella tavalla: avoin malli (LiveTalking + MuseTalk) omalla tai vuokratulla GPU:lla, tai valmis palvelu. Yksikään lähde ei näytä, että kumpikaan toimii reaaliajassa suomen kielellä.
- Pelkkä avatar per 3 h striimi (180 min): HeyGen 540,00 USD (hakutulos). Tavus 46,80 - 63,00 USD (trackerit, hakutulos). D-ID 63,00 USD API Scale -hinnalla (hakutulos). Simli 249 USD/kk Scale-paketti, jolla 20 striimiä mahtuu (hakutulos). Avoimen mallin GPU-vuokra 0,90 - 3,02 USD per 3 h (hakutulos).
- Koko ketju (avatar, puheentunnistus, kielimalli, ääni) per 3 h: avoin malli noin 3,01 - 6,91 USD. Simli-ketju noin 2,11 - 3,89 USD per striimi, lisäksi 249 USD kuukaudessa Scale-paketista (Päätelmä, osin hakutulosten ja oletusten varassa, ks. kohta "Koko ketjun hinta").
- Päätelmä: kustannus ratkaisee, mikä vaihtoehto on järkevä, mutta se ei yksin todista mitään. Yhden striimin hinta on muutama dollari vain avoimella mallilla (3,01 - 6,91 USD) ja Simlillä ilman kuukausimaksua (2,11 - 3,89 USD). Pelkkä avatar maksaa Tavusilla tai D-ID:llä 46,80 - 81,00 USD ja HeyGenillä 540 USD per striimi; HeyGenillä 20 striimiä kuukaudessa olisi 10 800 USD (540 x 20, Päätelmä). (Liidin korjaus tarkistuksen kohdan A mukaan, ei uudelleentarkistettu.)
- Suomalaisia lähteitä ei löytynyt yhteenkään vaihtoehtoon. Suomen huuliliikettä ei ole testattu missään lähteessä.
- EU:n AI-säädöksen tärkein velvoite tässä on artikla 50(1): ihmisille on kerrottava, että he ovat tekemisissä tekoälyjärjestelmän kanssa. Ajoitus on "viimeistään ensimmäisessä vuorovaikutuksessa tai altistuksessa" (tekstin tarkka sanamuoto ei avautunut, ks. Osa D).

## Taulukko: vaihtoehdot

Lyhenteet: "ei löytynyt" = haku ei tuottanut lähdettä. Lähdemerkinnät ovat rivin jälkeisissä kohdissa. "Tarkistettu" = tarkistajan raportissa avattu, ei tässä kierroksessa.

| Vaihtoehto | Hinta | Viive | Läpinäkyvä tausta / OBS-syöte | Suomen huuliliike | Oma tai generoitu kasvo | Lisenssi, kaupallinen käyttö | 3 h striimi (180 min) | 54 min puhetta (30 %) |
|---|---|---|---|---|---|---|---|---|
| HeyGen Avatar Realtime (A) | 0,05 USD/s = 3,00 USD/min, 720p vain (tarkistettu, developers.heygen.com/docs/pricing.md ei ratkennut tässä kierroksessa; hakutulos help.heygen.com) | ei löytynyt (ei ms-lukua) | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt (ehdot eivät avautuneet) | 540,00 USD (3,00 x 180) | 162,00 USD (vain jos laskutus olisi puheen mukaan, ei tuettu) |
| Tavus CVI (B) | Uusin hinnasto: 0,35 USD/min (Builder), 0,31 (Growth), 0,26 (Business), trackerit 2026-06-24 (hakutulos, usagepricing.com). Vanhempi tavus.io-luku: 0,37 USD/min ja 0,32 korkeammalla tasolla (hakutulos, tavus.io/pricing ei avautunut). Uudempi on 0,35 - 0,26 -sarja. | ~600 ms, valmistajan oma väite (hakutulos) | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | 0,35: 63,00 USD. 0,31: 55,80 USD. 0,26: 46,80 USD. Vanha 0,37: 66,60 USD. | 0,35: 18,90 USD. 0,31: 16,74 USD. 0,26: 14,04 USD. Vanha 0,37: 19,98 USD. |
| D-ID streaming (C) | API Launch 0,39 USD per streaming min (35 USD/kk vuosilaskutus, 90 streaming min, 35 / 90), API Scale 0,35 (138,60 / 400 min) (hakutulos, toolcolumn.com ja Stork). Hinta 0,45 USD/min on ei vahvistettu. | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | Build-taso: yksi lähde sanoo henkilökäyttöön, toinen ei listaa sitä API-tasoissa. Kaupalliseen käyttöön lähtökohta on Launch tai Scale (hakutulos). | Launch: 70,20 USD. Scale: 63,00 USD. 0,45 (ei vahvistettu): 81,00 USD. | Launch: 21,06 USD. Scale: 18,90 USD. 0,45 (ei vahvistettu): 24,30 USD. |
| Simli (D) | Scale 249 USD/kk, 27 500 min, 0,009 USD/min (hakemisto mystrika, hakutulos; 249 / 27 500 = 0,009). Hobby 10 USD/kk, 1 000 min, ilman tarkistusta tässä kierroksessa (tarkistettu, techyorker). 0,05 USD/min pay-as-you-go poistettu, ei lähdettä. | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | Marginaali 1,62 USD (0,009 x 180), kun kuukausimaksu on jo maksettu. Hobby: 10 USD kiinteästi 900 min, eli 5 striimiä. | Marginaali 0,49 USD (0,009 x 54). Kuukausimaksu ratkaisee. |
| Synthesia | ei löytynyt reaaliaikaista hintaa | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei laskettu | ei laskettu |
| Anam | ei löytynyt hintaa | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei löytynyt | ei laskettu | ei laskettu |
| LiveTalking + MuseTalk (E) | Ilmainen lähdekoodi, GPU-kustannus erikseen (ks. alla) | Ei ms-lukua; FPS 42 - 72 (sivu avattu, RTX-kortit) | Kyllä: WebRTC, RTMP, virtuaalikamera (sivu avattu) | ei löytynyt | ei löytynyt; kasvon lisenssi omalla vastuulla | LiveTalking Apache-2.0 (sivu avattu). MuseTalk-koodi MIT (github LICENSE, sivu avattu 2026-12-16). Painot "any purpose, even commercially", mutta HDTF-omistajan huomautus vaatii selvityksen (tarkistettu). | GPU: 0,90 - 3,02 USD (ks. alla) | GPU: sama, koska GPU vuokrataan kellon mukaan (ks. alla) |
| LiveTalking + Wav2Lip (F) | Sama kuin E | Sama kuin E | Kyllä (sama projekti) | ei löytynyt | ei löytynyt | EI kaupalliseen käyttöön: "any form of commercial use is strictly prohibited" (sivu avattu) | Sama kuin E | Sama kuin E |
| LivePortrait (G) | Ilmainen | Ei nopeusarvoa sivulla | ei löytynyt | ei löytynyt | ei löytynyt | MIT-koodi (sivu avattu). InsightFace-mallien "non-commercial" -rajoitus ei vahvistettu tarkistuksessa. | GPU-kustannus | GPU-kustannus |
| SadTalker (H) | Ilmainen | Ei reaaliaikaväitettä (sivu avattu) | ei löytynyt | ei löytynyt | ei löytynyt | Apache 2.0 (sivu avattu: "removed the non-commercial restriction") | GPU-kustannus | GPU-kustannus |

Huomio: sarakkeet "3 h striimi" ja "54 min" lasketaan vain hintojen perusteella. Palveluissa ei ole vahvistettu, laskutetaanko koko istunto (180 min) vai vain puhe (54 min). HeyGen-lähde puhuu istunnon kestosta, joten 180 min on se luku, joka on tuettu. Päätelmä: 54 min -sarake on vain vertailu eikä todennäköinen laskutus.

## Laskut

Kaikki laskut ovat USD. Jokainen luku on hinta kertaa minuutit.

- HeyGen: 3,00 USD/min x 180 min = 540,00 USD. 3,00 x 54 = 162,00 USD. Lähde: HeyGen-dokumentaatio (tarkistettu, ks. Sources 1).
- Tavus, uusin sarja: 0,35 x 180 = 63,00 USD. 0,31 x 180 = 55,80 USD. 0,26 x 180 = 46,80 USD. 0,35 x 54 = 18,90 USD. 0,31 x 54 = 16,74 USD. 0,26 x 54 = 14,04 USD. Vanha 0,37 x 180 = 66,60 USD, 0,37 x 54 = 19,98 USD. Lähde: usagepricing.com (hakutulos), tavus.io (hakutulos, ei avautunut).
- D-ID: 0,39 x 180 = 70,20 USD. 0,35 x 180 = 63,00 USD. 0,39 x 54 = 21,06 USD. 0,35 x 54 = 18,90 USD. Hinta 0,45 (ei vahvistettu): 0,45 x 180 = 81,00 USD, 0,45 x 54 = 24,30 USD. Lähde: toolcolumn.com ja Stork (hakutulos).
- Simli: 0,009 x 180 = 1,62 USD marginaalina, 0,009 x 54 = 0,49 USD. Scale-paketti 249 USD/kk, 180 min x 20 = 3 600 min, 3 600 < 27 500. Hobby 10 USD/kk, 1 000 min: 180 min x 5 = 900 min. Lähde: mystrika (hakutulos), techyorker (tarkistettu).
- Pilvi-GPU, 3 h = 180 min = 3 tuntia: L4 0,30 x 3 = 0,90 USD (GPU.ai, GetDeploying, hakutulos; sivu ei ratkennut tässä kierroksessa). L4 0,323 x 3 = 0,97 USD (ComputePrices, hakutulos, GPU.ai). L4 0,44 x 3 = 1,32 USD (Jarvislabs, hakutulos). A10G 1,00 x 3 = 3,00 USD (GetDeploying, hakutulos). g5.xlarge 1,006 x 3 = 3,02 USD (AWS, hakutulos, ei virallinen sivu).
- Päätelmä: ilman puhetta, kielimallia ja ääntä kustannus on pienempi kuin koko ketju. Kohdassa "Koko ketjun hinta" nämä lasketaan.

## Osa A: maksulliset reaaliaikaiset avatar-palvelut

- HeyGen: Virallinen kehittäjädokumentaatio ilmoittaa Avatar Realtime -istunnon hinnaksi 0,05 USD/s (self-serve), 720p vain (tarkistettu, developers.heygen.com/docs/pricing.md ei ratkennut tässä kierroksessa, hakutulos help.heygen.com). HeyGen LiveAvatar on erillinen tuote (hakutulos, help.heygen.com).
- Tavus: Uusin hinnasto (2026-06-24, trackerit): 0,35 USD/min Builder, 0,31 Growth, 0,26 Business (hakutulos, usagepricing.com/blueprint/activity/tavus-2026-06-24-cvi-ladder-expanded). Ristiriitaista tietoa: Builder-tason sisältämät minuutit vaihtelevat lähteissä (hakutulos). Viive "alle 600 ms" on Tavus-blogin väite (hakutulos, ei tarkistettu).
- D-ID: Hinnat 0,35 - 0,39 USD/min ovat kolmannen osapuolen laskelmia API-tasoista (hakutulos, toolcolumn.com ja Stork). Hinta 0,45 USD/min ei vahvistunut mistään lähteestä tässä kierroksessa. Activepieces mainitsee 0,59 USD per valmis minuutti, joka vaikuttaa offline-videoon (hakutulos, ei tarkistettu).
- Simli: Scale-paketti 249 USD/kk sisältää 27 500 min, 0,009 USD/min, 50 rinnakkaista (hakemisto, hakutulos). Hobby 10 USD/kk, 1 000 min (tarkistettu, techyorker). Simlin oma hinnasto ei avautunut. Simli ei ollut haun tuloksissa, kun hintaa haettiin uudelleen.
- Synthesia ja Anam: Hakutuloksissa ei löytynyt reaaliaikaista hintaa tai viiveitä.
- Yleinen havainto (hakutulos, HeyGen-vertailu): Simli, Anam ja LemonSlice renderöivät kasvon, ja puhe, kielimalli ja ääni maksetaan erikseen.

## Osa B: avoimen lähdekoodin mallit

- LiveTalking (Apache-2.0, sivu avattu): Tukee WebRTC-, RTMP- ja virtuaalikamera-ulostuloa. FPS-luvut: wav2lip256 RTX 3060 60 FPS, RTX 3080Ti 120 FPS; musetalk RTX 3080Ti 42 FPS, RTX 3090 45 FPS, RTX 4090 72 FPS. Reaaliajan raja on 25 FPS sekä inferenssi että lopullinen striimi (sivu avattu). VRAM ei ole sivulla. Lisenssiehto: videot, jotka julkaistaan Bilibili-, WeChat- ja Douyin-alustoilla, pitää merkitä LiveTalking-vesileimalla (sivu avattu). Kaupallinen maksullinen versio on olemassa (sivu avattu).
- MuseTalk (MIT koodi, sivu avattu 2026-12-16 github LICENSE): Koodi on MIT-lisenssin alainen, ja se sallii kaupallisen käytön. Mallipainot "available for any purpose, even commercially" (tarkistettu, README). Malli on koulutettu HDTF- ja yksityisellä aineistolla. Sivu pyytää ottamaan yhteyttä HDTF-omistajaan kaupallisissa asioissa, joten tämä kohta vaatii selvityksen ennen käyttöä. README: "30fps+ on an NVIDIA Tesla V100" (sivu avattu aiemmin). Demo testattiin RTX 3050 Ti Laptop 4 GB VRAM -koneella, 8 s video kesti noin 5 min fp16 (sivu avattu), eli ei reaaliaikainen.
- Wav2Lip (sivu avattu): Lisenssi ei ole MIT. Sivu: "This repository can only be used for personal/research/non-commercial purposes." Malli on koulutettu LRS2-aineistolla, ja "any form of commercial use is strictly prohibited". Kaupallinen versio tarjotaan Sync Labsin kautta. Tästä seuraa, että Wav2Lip-pohjainen ratkaisu ei käy kaupalliseen striimipalveluun. Wav2Lip on ainoa tarkistettu malli, jonka lisenssi estää kaupallisen käytön.
- LivePortrait (MIT, sivu avattu): Koodi MIT, mutta InsightFace-tunnistusmallit "for non-commercial research purposes only" (sivu avattu aiemmin, ei vahvistettu tarkistuksessa). Nopeutta ei ole sivulla. Ei reaaliaikaväitettä.
- SadTalker (Apache 2.0, sivu avattu): Sivu kertoo, että ei-kaupallinen rajoitus on poistettu. Ei nopeus- tai VRAM-tietoa. Ei reaaliaikaväitettä.
- Pilvi vs. oma PC: LiveTalkingin FPS-luvut koskevat kuluttaja-GPU:ta (RTX 3060 - 4090). Pilvi-GPU ei vaadi striimaajan konetta, mutta viivettä ei ole mitattu. Päätelmä: reaaliaikaisuutta vuokratulla L4- tai A10G-GPU:lla ei ole näytetty missään lähteessä. Niiden FPS-lukuja ei ole, eikä niitä voi johtaa RTX-korttien luvuista.
- Suomen huuliliike: Ei lähdettä yhdellekään mallille (ei löytynyt). LiveTalkingin ja MuseTalkin koulutusaineisto on englanninkielinen tai yleinen (sivu avattu, HDTF). Päätelmä: suomen huuliliike on testattava itse.

## Osa C: onko olemassa tuotetta, jossa tekoäly esiintyy ihmismäisenä vieraana tai toisena kamerana

Ei löytynyt tuotetta, jossa AI esiintyy ihmismäisenä vieraana toisessa kamerakuvassa. Streamlabsin Intelligent Streaming Agent (Streamlabs Desktop) lisää avatarin Co-host Browser Source -lähteenä, ja se voi olla 2D- tai 3D-hahmo; 3D-vaihtoehto on mainostettu "more human-like companion" -hahmona (hakutulos, streamlabs.com ja NVIDIA-blogi, ei tarkistettu tässä kierroksessa). Se on siis overlay-tyyppinen hahmo, ei toinen kamera. Wondershare Virbo tarjoaa virtuaalisia striimaajia kirjastosta, ja Stream Buddy on puhe- ja tekstikumppani ilman kuvaa (hakutulos). Suomalainen Afterlife tekee tekoälyavatareita julkisuuden henkilöille, mutta se ei ole striimikumppani (hakutulos, yrittajat.fi, ei suomalaista lähdettä teknologian osalta). Arvio ärsytyksestä: yksi arvostelu kuvaa Streamlabsin hahmoa sanoin "they seriously unsettle me" (hakutulos, gamesradar-otsikko).

## Osa D: riskit

- Suomen huuliliike: ei testattu missään lähteessä (ei löytynyt).
- Uncanny valley: Streamlabs-arvostelun otsikko kuvaa hahmoa epämiellyttäväksi (hakutulos, gamesradar). Streamhub-blogissa (suomeksi) mainitaan riski, että valmiit AI-mallit näyttävät geneerisiltä (hakutulos).
- Avoimuusvelvoite Kick: Kickin ohjeen mukaan realistinen AI-sisältö pitää ilmoittaa striimin otsikossa tai ruudulla (hakutulos, NY AG -raportti, joka lainaa Kickin ohjetta syksy 2025). Vuoden 2026 versio vaatii suostumuksen ja selkeän ilmoituksen, kun sisältö jäljittelee todellisuutta (hakutulos). Kick-ohje itse ei avautunut. Ei suomalaista lähdettä.
- Avoimuusvelvoite YouTube: YouTube vaatii ilmoittamaan realistisen synteettisen sisällön (hakutulos, support.google.com/youtube/answer/14328491). Sivu ei avautunut, joten live-striimien käsittelyä ei varmistettu.
- EU:n tekoälysäädös (Asetus (EU) 2024/1689), artikla 50. Tässä kohdassa tiedossa on kolme asiaa:
  - Artikla 50(1): tarjoajan on suunniteltava järjestelmä niin, että luonnolliset henkilöt tietävät olevansa tekemisissä tekoälyjärjestelmän kanssa (hakutulos, AI Act -palvelupiste, ai-act-service-desk.ec.europa.eu/en/ai-act/article-50, ei suomalaista lähdettä). Tämä on tärkein velvoite, koska katsoja puhuu hahmon kanssa.
  - Artikla 50(4): syväväärennöksen ilmoittaminen kuuluu käyttöönottajalle (hakutulos, artificialintelligenceact.eu/fi/article/50/ tiivistelmä). Päätelmä: fiktiivinen hahmo ei välttämättä ole syväväärennös (ei vahvistettu lähteestä). Taiteellisesta tai luovasta poikkeuksesta artikla 50(4):ssä ei ole lähdettä tässä kierroksessa.
  - Ajoitus: "viimeistään ensimmäisessä vuorovaikutuksessa tai altistuksessa" on tarkistajan oma muistiinpano artiklasta 50(5), ei tarkistettu lähteestä (unverified). Komission ohjeiden mukaan avoimuusvelvoitteet sovelletaan 2.8.2026 alkaen (hakutulos, digital-strategy.ec.europa.eu, ei suomalaista lähdettä).
  - Suomen virallista lainsäädäntötekstiä (EUR-Lex, suomeksi) ei saatu auki tässä ympäristössä (eur-lex.europa.eu ei ratkennut). Suomessa valvoo Traficom (hakutulos, traficom.fi, ei avautunut). Sanamuodot ovat unverified, kunnes ne tarkistetaan EUR-Lexistä.
  - Päätelmä: ilmoitus pitää antaa vuorovaikutuksen alussa ja vastaavasti näkyvästi. Koko striimin ajan ilmoittaminen ei ole vaatimus, jota mikään lähde tässä tukee.
- Oikeudet kasvoon ja ääneen: ei tutkittu tässä vaiheessa (ei lähdettä). Yksityisyys ja henkilötiedot: ei tutkittu.
- Viive: ei mitattu Suomen kielellä. Tavusin 600 ms on valmistajan väite (hakutulos). Keskustelu, jossa vastaus viivästyy, voi tuntua kömpelöltä. Päätelmä: kahden sekunnin viive on todennäköisesti liian pitkä (Päätelmä, ei lähdettä).

## Koko ketjun hinta yhdelle 3 tunnin striimille

Avatar ei ole koko hinta. Ketjuun kuuluu puheentunnistus (STT), kielimalli ja ääni (TTS). Tässä lasketaan kaksi vaihtoehtoa: (a) avoin malli LiveTalking + MuseTalk vuokratulla GPU:lla ja (b) halvin maksullinen palvelu, Simli.

Oletukset:
- Striimi 180 min, avatar näkyy 180 min (Inference, sama oletus kuin tiedostossa).
- Avatar puhuu 54 min (30 %), noin 48 600 merkkiä (Inference, oletus tiedostosta /home/user/taitomaatti/work/tuote-peli/2-pelaaja-assistentti.md, kohta 6).
- Puheentunnistus käy koko 180 min (varovainen oletus, Inference).
- Kielimalli, Päätelmä: suomen teksti on noin 3 merkkiä per token, joten 48 600 merkkiä on noin 16 200 tokenia vastausta. Streamerin puhe syötteenä on oletettu samaksi määräksi, 16 200 tokenia. Järjestelmäkehote 2 000 tokenia per vuoro, 60 vuoroa (yksi per 3 min), eli 120 000 tokenia. Syöte yhteensä 136 200 tokenia. Herkkyys: jos koko keskusteluhistoria lähetetään joka vuorolla, keskimäärin 8 000 tokenia x 60 vuoroa = 480 000 lisää syötettä. Päätelmä: suomen token-määrä on arvio, ei mitattu.

Hinnat ja laskut:

- GPU (a): L4 0,30 USD/h (GetDeploying, hakutulos), 0,30 x 3 = 0,90 USD. g5.xlarge 1,006 USD/h (AWS, hakutulos), 1,006 x 3 = 3,02 USD. Ei suomalaista lähdettä.
- Puheentunnistus (a ja b): Deepgram 0,29 USD/h pay-as-you-go (hakutulos, deepgram.com/pricing.md, ei avattu). 0,29 x 3 = 0,87 USD. Minuuttihinta 0,0077 USD/min (hakutulos), 0,0077 x 180 = 1,39 USD. Suomen kielen tuki ei tarkistettu. Ei suomalaista lähdettä.
- Ääni (a ja b): Inworld TTS 25 USD per miljoona merkkiä (hakutulos, inworld.ai/tts ja docs.inworld.ai). 25 x 48 600 / 1 000 000 = 1,215, eli 1,22 USD. ElevenLabs Flash v2.5 0,05 USD per 1 000 merkkiä (hakutulos, elevenlabs.io/pricing/api, ei englanninkielinen sivu). 0,05 x 48,6 = 2,43 USD. Ei suomalaista lähdettä.
- Kielimalli (a ja b): Claude Haiku 5.5, 0,10 USD per miljoona syötetokenia ja 0,50 USD per miljoona tuloste tokenia, kun kehote on alle 100 000 tokenia (sivu avattu, platform.claude.com/docs/en/about-claude/pricing, 2026-12-16). Ei suomalaista lähdettä. Laskut: 136 200 x 0,10 / 1 000 000 = 0,0136 USD. 16 200 x 0,50 / 1 000 000 = 0,0081 USD. Yhteensä 0,0217, eli 0,02 USD per striimi. Herkkyys: (136 200 + 480 000) x 0,10 / 1 000 000 = 0,0616, plus 0,0081 = 0,0697, eli 0,07 USD per striimi.

(a) Avoin malli LiveTalking + MuseTalk, koko ketju:

| Osa | Matala | Korkea |
|---|---|---|
| GPU, L4 0,30 tai g5.xlarge 1,006 USD/h | 0,90 | 3,02 |
| Puheentunnistus, Deepgram 0,29/h tai 0,0077/min | 0,87 | 1,39 |
| Ääni, Inworld 25 $/M tai ElevenLabs 0,05 $/1 000 | 1,22 | 2,43 |
| Kielimalli, Haiku 5.5 | 0,02 | 0,07 |
| Yhteensä per 3 h striimi | 3,01 | 6,91 |
| 20 striimiä kuukaudessa (60 h) | 60,20 | 138,20 |

Laskut: 0,90 + 0,87 + 1,22 + 0,02 = 3,01. 3,02 + 1,39 + 2,43 + 0,07 = 6,91. 3,01 x 20 = 60,20. 6,91 x 20 = 138,20. GPU on laskettu vain 180 min ajalta. Ei sisällä GPU:n käyttämättömiä tunteja, asennusta, tallennusta eikä siirtoa.

(b) Halvin maksullinen palvelu, Simli:

Simli renderöi kasvon. Puheentunnistus, kielimalli ja ääni maksetaan erikseen (hakutulos, yleinen havainto). Simlin oman äänivaihtoehdon hinta ja kielituki ei löytynyt.

- Per striimi ilman Simlin kuukausimaksua: matala 0,87 + 1,22 + 0,02 = 2,11 USD. Korkea 1,39 + 2,43 + 0,07 = 3,89 USD.
- Simli Scale 249 USD/kk, 20 striimiä = 3 600 min, mikä mahtuu 27 500 min pakettiin. Kuukausimaksu kattaa siis kaikki 20 striimiä.
- 20 striimiä kuukaudessa Scale-paketilla: matala 249 + 20 x 2,11 = 291,20 USD. Korkea 249 + 20 x 3,89 = 326,80 USD.
- Hobby 10 USD/kk, 1 000 min: 5 striimiä = 900 min mahtuu. 5 striimiä: matala 10 + 5 x 2,11 = 20,55 USD. Korkea 10 + 5 x 3,89 = 29,45 USD. 20 striimiä ei mahdu Hobbyyn (3 600 min > 1 000 min).
- Marginaali 1,62 USD per striimi (0,009 x 180) on vain vertailu. Päätelmä: se ei ole laskutustapa, jos kuukausimaksu on jo maksettu.
- Päätelmä: Simlin per-striimi-luku on marginaali. Todellinen hinta on kuukausimaksu, joka on kiinteä, eli kannattaa vertailla 249 USD/kk pakettia ja 10 USD/kk pakettia aina kuukausitasolla.

Vertailu: avoin malli on halvempi per striimi, mutta vaatii GPU:n ylläpitoa, asennusta ja mitattua reaaliaikaisuutta. Viidellä striimillä kuukaudessa Simli Hobby (20,55 - 29,45 USD) ja avoin malli (15,05 - 34,55 USD) ovat samaa luokkaa, eikä selvää eroa synny; Hobby-tason kaupallisen käytön ehtoja ei ole tarkistettu. (Liidin korjaus tarkistuksen kohdan B mukaan, ei uudelleentarkistettu.) Päätelmä: avoin malli on edullisempi, jos GPU on käytettävissä ja reaaliaikaisuus toimii suomella. Simli on kiinteä ja helpompi, mutta ei todistettu.

Puuttuu: Suomen puheentunnistuksen tarkkuus ja kielituki (ei tarkistettu), äänen laatu suomeksi (ei tarkistettu), viive koko ketjussa (ei mitattu), GPU:n käyttämättömät tunnit, EUR-muunnos ja ALV.

## Osa E: Alustasäännöt ja toteutus

Twitch: Ei erillistä AI-äänen tai AI-hahmon merkintävaatimusta (hakutulos, GamesBeat, Dan Clancy). YouTube: Realistisesti muokattu tai synteettinen sisältö on ilmoitettava (hakutulos, support.google.com, sivu ei avautunut tarkistuksessa). Kick: AI-sisällön merkintä (hakutulos, kolmannen osapuolen lähteet). Suomalaista lähdettä alustasäännöille ei löytynyt.

## Aukot

- developers.heygen.com, d-id.com, tavus.io, simli.ai, getdeploying.com, eur-lex.europa.eu, support.google.com, traficom.fi ja aws.amazon.com eivät ratkenneet tässä ympäristössä tai eivät avautuneet. Hinnat ja ehdot ovat hakutuloksista tai kolmannen osapuolen lähteistä. Ne pitää tarkistaa virallisilta sivuilta ennen päätöstä.
- Mikään lähde ei kerro viivettä millisekunteina palveluille HeyGen, D-ID tai Simli.
- Läpinäkyvä tausta ja OBS-yhteensopivuus on varmistettu vain LiveTalkingille.
- Suomen huuliliikettä ei ole testattu yhdessäkään vaihtoehdossa.
- Kaupallisen käytön ehdot palveluille (HeyGen, Tavus, D-ID, Simli) eivät avautuneet.
- Oma kasvo ja mukautettu hahmo: ei varmistettu yhdessäkään palvelussa.
- Pilvi-GPU: ei virallista hintasivua. GPU.ai 0,30 USD/h on vain GetDeploying-hakutulos, ja ComputePrices antaa 0,323 USD/h. Kaikki GPU-hinnat ovat kolmannen osapuolen lähteitä.
- VRAM-vaatimuksia ei löytynyt yhdeltäkään avoimelta mallilta virallisella sivulla.
- EUR-kurssi ja ALV puuttuvat.
- Simli-hinnat: Hobby ja Scale ovat hakemisto- tai tarkistajalähteestä, eikä Simlin oma sivu avautunut.
- Artikla 50: täysi sanamuoto suomeksi ei ole tarkistettu (EUR-Lex ei ratkennut). Ajoitus "viimeistään ensimmäisessä vuorovaikutuksessa" on unverified.
- Kielimallin hinta on tarkistettu vain Anthropicin sivulta, eikä suomen kielen tokenimäärää ole mitattu. Token-arvio on Päätelmä.
- Oikeudet kasvoon ja ääneen, yksityisyys, Finnish-yksityisyyslaki: ei tutkittu.
- Ei suomalaisia lähteitä hinnoille, viiveille, lisensseille, pilvi-GPU:lle tai kielimallin hinnoille.

## Sources
1. HeyGen developer pricing, Avatar Realtime $0.05/s, 720p (tarkistettu, sivu ei ratkennut tässä) https://developers.heygen.com/docs/pricing.md (accessed 2026-12-16)
2. HeyGen API pricing, credits explained (hakutulos) https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained (accessed 2026-12-16)
3. HeyGen API pricing, G2 guide (hakutulos) https://www.g2.com/articles/heygen-api-pricing (accessed 2026-12-16)
4. Tavus pricing (hakutulos, sivu ei avautunut) https://tavus.io/pricing (accessed 2026-12-16)
5. Tavus CVI ladder 2026-06-24, usagepricing (hakutulos) https://www.usagepricing.com/blueprint/activity/tavus-2026-06-24-cvi-ladder-expanded (accessed 2026-12-16)
6. Tavus conversational video AI cost comparison, 600 ms claim (hakutulos) https://tavus.io/blog/conversational-video-ai-cost-comparison (accessed 2026-12-16)
7. Tavus pricing tracker, eesel (hakutulos) https://www.eesel.ai/blog/en/tavus-pricing.md (accessed 2026-12-16)
8. D-ID pricing, ToolColumn (hakutulos) https://www.toolcolumn.com/pricing/d-id-pricing (accessed 2026-12-16)
9. D-ID API alternative, Stork (hakutulos) https://www.stork.ai/developers/d-id-api-alternative (accessed 2026-12-16)
10. D-ID pricing 2026, Activepieces (hakutulos) https://www.activepieces.com/blog/d-id-pricing-2026-every-plan-cost-and-limit (accessed 2026-12-16)
11. D-ID pricing 2026, Creatify (hakutulos) https://creatify.ai/blog/d-id-pricing-(2026)-plans-credits-and-what-you-ll-actually-pay (accessed 2026-12-16)
12. Simli pricing directory, Scale plan (hakutulos) https://mystrika.com/directory/business-softwares/simli (accessed 2026-12-16)
13. Simli Hobby plan, techyorker (tarkistajan raportti, ei tässä kierroksessa) https://techyorker.com/products/simli (accessed 2026-12-16)
14. Real-time talking avatars compared, Stork (hakutulos) https://www.stork.ai/blog/real-time-talking-avatars-compared.md (accessed 2026-12-16)
15. LiveTalking, GitHub (sivu avattu aiemmin) https://github.com/lipku/LiveTalking (accessed 2026-12-16)
16. MuseTalk, GitHub (sivu avattu aiemmin) https://github.com/TMElyralab/MuseTalk (accessed 2026-12-16)
17. MuseTalk LICENSE, MIT (sivu avattu) https://github.com/TMElyralab/MuseTalk/blob/main/LICENSE (accessed 2026-12-16)
18. Wav2Lip, GitHub (sivu avattu aiemmin) https://github.com/Rudrabha/Wav2Lip (accessed 2026-12-16)
19. LivePortrait, GitHub (sivu avattu aiemmin) https://github.com/KwaiVGI/LivePortrait (accessed 2026-12-16)
20. LivePortrait LICENSE, raw (sivu avattu aiemmin) https://raw.githubusercontent.com/KwaiVGI/LivePortrait/main/LICENSE (accessed 2026-12-16)
21. SadTalker, GitHub (sivu avattu aiemmin) https://github.com/OpenTalker/SadTalker (accessed 2026-12-16)
22. Jarvislabs L4 price (hakutulos) https://jarvislabs.ai/blog/l4-gpu-price (accessed 2026-12-16)
23. GetDeploying, L4 price list, GPU.ai 0,30 (hakutulos, sivu ei ratkennut) https://getdeploying.com/gpus/nvidia-l4 (accessed 2026-12-16)
24. ComputePrices, L4 (hakutulos) https://computeprices.com/providers/gpu/gpus/l4 (accessed 2026-12-16)
25. GetDeploying A10G (hakutulos) https://getdeploying.com/gpus/nvidia-a10g (accessed 2026-12-16)
26. Spheron A10G vs T4 (hakutulos) https://www.spheron.network/blog/nvidia-a10g-vs-t4-cheapest-gpu-for-small-model-inference-2026/ (accessed 2026-12-16)
27. EU AI Act article 50, AI Act service desk (hakutulos, ei suomalaista lähdettä) https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 (accessed 2026-12-16)
28. EU AI Act article 50, suomeksi, tiivistelmä (hakutulos) https://artificialintelligenceact.eu/fi/article/50/ (accessed 2026-12-16)
29. Commission guidelines on transparency obligations (hakutulos, ei suomalaista lähdettä) https://digital-strategy.ec.europa.eu/fi/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems (accessed 2026-12-16)
30. Traficom, AI transparency guidance (hakutulos, sivu ei avautunut) https://traficom.fi/en/news/more-transparency-now-required-when-ai-used-traficom-published-guidance-new-obligations (accessed 2026-12-16)
31. Claude API pricing, Haiku 5.5 $0.10 / $0.50 per MTok (sivu avattu) https://platform.claude.com/docs/en/about-claude/pricing (accessed 2026-12-16)
32. Deepgram pricing (hakutulos, ei avattu) https://deepgram.com/pricing.md (accessed 2026-12-16)
33. Inworld TTS page (hakutulos) https://www.inworld.ai/tts (accessed 2026-12-16)
34. ElevenLabs API pricing (hakutulos, ei englanninkielinen sivu) https://elevenlabs.io/pricing/api (accessed 2026-12-16)
35. Oma kirjoitus: /home/user/taitomaatti/work/tuote-peli/2-pelaaja-assistentti.md (kohta 6, puheen ja merkkien oletukset ja hinnat) (accessed 2026-12-16)
36. Tarkistajan raportti: /home/user/taitomaatti/work/studioapuri/1-vertailu.check.md (accessed 2026-12-16)
37. Streamlabs Intelligent Streaming Agent (hakutulos) https://streamlabs.com/content-hub/post/introducing-streamlabs-new-intelligent-streaming-assistant-in-collaboration-with-nvidia-and-inworld-ai (accessed 2026-12-16)
38. Kick policy, NY AG report, 2025 Q4 (hakutulos) https://ag.ny.gov/sites/default/files/social-media-policy-report/2025-q4-kick-streaming-pty-ltd-policy.pdf (accessed 2026-12-16)
39. YouTube, disclosing GenAI content (hakutulos, sivu ei avautunut) https://support.google.com/youtube/answer/14328491?hl=en (accessed 2026-12-16)
40. Streamhub, AI avatars in streaming (suomeksi, hakutulos) https://streamhub.world/fi/streamer-blog/streaming/1558-the-rise-of-ai-in-streaming-virtual-avatars-content-generation-and-more/ (accessed 2026-12-16)
41. Yrittajat, Afterlife AI-avatarit (suomeksi, hakutulos) https://www.yrittajat.fi/uutiset/teknologiayritys-haluaa-valloittaa-maailman-tekoalyavatareilla-suomalaisjulkkisten-virtuaaliversiot-ovat-vasta-alku/ (accessed 2026-12-16)

## Gaps
- Ei viiveitä millisekunteina HeyGen-, D-ID- tai Simli-palveluille.
- Ei läpinäkyvän taustan tai OBS-syötteen vahvistusta palveluille (HeyGen, Tavus, D-ID, Simli).
- Ei kaupallisen jälleenmyynnin tai striimilähetysten ehtoja palveluille.
- Ei oman kasvon tai mukautetun hahmon ehtoja.
- Suomen huuliliike: ei lähdettä eikä testiä yhdellekään vaihtoehdolle.
- Suomen puheentunnistuksen ja äänen laatu: ei tarkistettu.
- VRAM-vaatimukset avoimille malleille puuttuvat virallisilta sivuilta.
- Pilvi-GPU: ei virallista hintasivua. Hinnat ovat kolmannen osapuolen tietoja.
- Real-time L4- tai A10G-GPU:lla ei ole näytetty mitään lähdettä.
- EUR-muunnos ja ALV puuttuvat.
- EUR-Lex (suomeksi) ei ratkennut, joten artikla 50 -sanamuodot ovat unverified.
- Kick-ohjeen ja YouTube-ohjeen alkuperäiset tekstit eivät avautuneet.
- Oikeudet kasvoon ja ääneen, yksityisyys: ei tutkittu.
- Ei suomalaista lähdettä hinnoille, viiveille, lisensseille, GPU-hinnoille tai kielimallin hinnoille.
- Simli Hobby- ja Scale-hinnat eivät ratkenneet tässä kierroksessa, ja Simlin oma hinnasto ei avautunut.
- Deepgram ja ElevenLabs: hinnat eivät avautuneet omalta sivulta tässä kierroksessa.
- Suomen token-määrä on Päätelmä, ei mitattu.
