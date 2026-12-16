# Tuote-5k, vaihe 1f, askel 1: työkalu PC-pelaajille, vaihtoehdot

Päivä: 2026-12-16. Tämä kierros: 17 verkkohakua (budjetti 18), 0 EUR. Sivut pubg.com ja support.riotgames.com eivät ratkea tästä ympäristöstä, joten kaikki väitteet ovat hakutulosten tiivistelmiä, ellei toisin mainita. Merkintä "(hakutulos)" tarkoittaa hakutuloksen tekstiä, ei avattua sivua. Suomenkielistä lähdettä ei löytynyt yhdellekään kilpailijalle, anti-cheat-ehdolle eikä lisenssille (no Finnish source found). Suomenkielinen haku tuotti vain myyjien ja yleisten oppaiden sivuja, joita ei käytetty väitteiden perustana.

## Lyhyesti

- Top 2: A, ääniohjattu paikallinen klipin tallennus OBS:lle, ja D, offline-pystyklippi tekstityksellä.
- Todellinen aukko löytyi vain kapea. Medal tekee äänikomennon "clip that" (hakutulos), mutta sen tiedot kertovat tilistä ja pilvestä. Eklipse vaatii tilin (hakutulos). RecordThat on avoimen lähdekoodin projekti, joka käynnistää ShadowPlayn tai Game Barin tallennuksen äänellä (hakutulos, ei vahvistettu). Ilmainen kopio on siis jo olemassa.
- Suurin aukko: yhtään näyttöä siitä, että kukaan maksaisi tästä, ei löytynyt. Ilmaiset työkalut tekevät ydintoiminnon jo.
- 5 000 EUR/kk vaatii 544 maksavaa ostajaa kuukaudessa 9,99 USD:n hinnalla (ennen maksuja, laskelma kohdassa 6). Mitään lähdettä tai näyttöä, että tämä on realistista, ei löytynyt.

## Ranking rule

1. Ehdokas poistetaan, jos anti-cheat-riski on korkea (muistin luku, overlay tai syötteen simulointi).
2. Jäljelle jääneet järjestetään: (a) todellinen aukko ilmaisiin työkaluihin, (b) kuinka nopeasti ilmainen työkalu voi kopioida sen (inference), (c) testattavuus agenteilla Linuxissa, (d) 0 EUR -käynnistys.
3. Ehdokas, jonka aukko on tarkistamatta, sijoittuu alemmas kuin ehdokas, jonka aukko on tarkistettu, vaikka muut ominaisuudet olisivat samat.

## Ehdokkaat

Kaikki ehdokkaat käyttävät samaa hintalaskelmaa (kohta 6 alla). Taulukko vertailuun on kohdassa "Vertailutaulukko".

### A. Ääniohjattu paikallinen klipin tallennus (OBS replay buffer + offline puhetunnistus)

Idea: pelaaja sanoo "tallenna tuo", ja ohjelma tallentaa viimeiset sekunnit OBS:n replay bufferista. Puhetunnistus ajetaan paikallisesti.

1. Ilmaiset kilpailijat:
   - NVIDIA: Instant Replay -tallennus ja oletus Alt+F10 (hakutulos, https://www.bgr.com/2222483/5-solutions-nvidia-instant-replay-issues/). Lähteet ovat ristiriitaisia puskurin pituudesta (5 min vs. 20 min) ja NVIDIA oman sivun mukaan 30 s (hakutulos, https://www.nvidia.co.uk/geforce/geforce-experience/shadowplay/). Ei äänikomentoa.
   - AMD ReLive: Instant Replay, hotkey ja puskuri (hakutulos, https://www.amd.com/en/resources/support-articles/faqs/dh-023.html). PCWorld kertoo oletuksena 1 min (hakutulos, https://www.pcworld.com/article/3319476/gaming/amd-relive-review.html). Ei äänikomentoa.
   - Steam Game Recording: taustatallennus ja kohokohtamerkit, pikanäppäimet lähteiden mukaan ristiriitaisia (hakutulos, https://help.steampowered.com/faqs/view/23B7-49AD-4A28-9590). Ei tallenna "viimeiset X sekuntia" -toimintoa oletuksena (hakutulos, Steam-yhteisön keskustelu).
   - Medal: ilmainen, F8 tallentaa klipin, ääni "clip that" on lueteltu ominaisuutena (hakutulos, https://medal.tv/learn/how-to-clip-on-pc). Premium-hinta lähteiden mukaan 9,99 USD/kk tai 7,99 USD/kk vuosilaskutuksella (hakutulos, https://toolradar.com/tools/medal-tv/pricing, kolmannen osapuolen sivu).
   - Overwolf Outplayed: automaattinen tapahtumapohjainen klippi tuetuissa peleissä, asennus vaatii Overwolfin (hakutulos, https://support.overwolf.com/support/solutions/articles/9000268210-outplayed-quick-set-up-guide). PUBG:n tuki ei ole tarkistettu.
   - Eklipse: äänikomennot "clip this" ja "clip that", mutta vaatii tilin ja linkityksen striimialustoihin (hakutulos, https://blog.eklipse.gg/eklipse-news-and-guide/clip-gameplay-pc-eklipse-command.html).
   - RecordThat: avoin lähdekoodi, ääni käynnistää ShadowPlayn tai Game Barin klipin tallennuksen (hakutulos, https://fr.github.com/JESIII/RecordThat, peili, ei virallinen repo). Offline-toiminta ja lisenssi tarkistamatta.
   - OBS: pyyntö SaveReplayBuffer ei vaadi parametreja ja vastaa hotkey-tallennusta (hakutulos, https://beta.pkg.go.dev/github.com/andreykaipov/goobs@v0.6.0/api/requests/replay_buffer, dokumentaatio on obs-websocket v4:stä, ei v5:stä). Tiedostonimen valinta pyynnössä ei ollut vielä 2023 (hakutulos, https://obsproject.com/forum/threads/websocket-replay-file-name.171953/).
   - Aukko: täysin paikallinen, tilitön äänikomento, joka ei ole sidottu NVIDIAan tai AMD:hen ja toimii OBS:n kanssa. Medal ja Eklipse tekevät äänen osan, mutta eivät tilitöntä ja offline-versiota (hakutulos). RecordThat on lähin kilpailija, joten aukko on kapea (Inference).
2. Syy maksaa: ei vahvaa. Ilmainen RecordThat ja Medal kattavat perustoiminnon. Ainoa mahdollinen peruste on yksityisyys, vakaa toiminta ja tuki (Inference, ei lähdettä). Oman AI:n kopiointi on vaikeaa vain siksi, että chat-malli ei kuuntele mikrofonia eikä ohjaa OBS:ää ilman erillistä ohjelmaa (Inference).
3. Anti-cheat ja pelin ehdot:
   - Tool ei lue muistia, ei piirrä overlayta eikä simuloi syötettä. Se lähettää pyynnön OBS:lle paikallisesti. Tämä on matalan riskin malli kohdan "vain tallennus tai OBS" mukaisesti.
   - PUBG: kehittäjän kirjeen mukaan luvattomat kolmannen osapuolen ohjelmat rankaistaan "nimestä tai muodosta riippumatta", ja rangaistuksena voi olla tilin esto ilman varoitusta (hakutulos, https://pubg.com/news/10338, sivu ei avautunut). Ohjelmaa ei nimetä.
   - PUBG 2018: ReShade estettiin, ja kehittäjä sanoi, että harmittomat ohjelmat kuten NVIDIA ShadowPlay voidaan estää tilapäisesti. Pelaajia ei bannattu ReShaden takia (hakutulos, https://www.pcgamer.com/pubg-banned-over-1-million-players-in-january-new-anti-cheat-measures-block-reshade). Nykytilanne ei ole tarkistettu.
   - Riot: ilmoitettu muistin esto tuntemattomille kolmannen osapuolen sovelluksille 6.10.2026 alkaen, ja hyväksytyille työkaluille siirtymäaika huhtikuuhun 2027 (hakutulos, https://support.riotgames.com/ar-ae/riot/performance/game-memory-access-removed-for-third-party-apps). Riot ei kuvaa tallennusta, ja Vanguardissa ei ole sallittujen listaa (hakutulos, https://www.riotgames.com/en/DevRel/vanguard-faq). Riot ei koske PUBG:tä, mutta suunta on selvä (Inference).
   - BattlEye: PUBG:n käyttämän BattlEyen omaa politiikkaa ei löytynyt lähdettä (Gap). Easy Anti-Cheat: ei haettu (Gap). Vanguard: kohta yllä.
   - Riski: matala, ei nolla. Tarkista PUBG:n nykyinen kanta ennen julkaisua.
4. Rakentaminen ja testaus:
   - Agentit voivat Linuxissa: OBS-websocket-asiakkaan logiikka mock-palvelimella, pyyntöjen ja virheiden käsittely, puhetunnistuksen testit äänitiedostoilla, yksikkötestit ja Linux-buildi (Inference). Ei GPU:ta, joten puhetunnistus CPU:lla on hidas (Inference, ei mitattu).
   - Vain omistaja voi testata Windowsissa: OBS-asetukset, hotkey, pelin ääni, mikrofoni, toiminta PUBG:n kanssa ja mahdolliset väärät estot.
   - Avoimet osat ja lisenssit:
     - whisper.cpp: MIT (hakutulos, https://github.com/ggml-org/whisper.cpp; Debian-paketin README, https://sources.debian.org/src/whisper.cpp/1.8.2%2Bdfsg-2/README.md). Kaupallinen käyttö sallittu, MIT:n ehdot.
     - Vosk API: Apache-2.0 (hakutulos, https://www.linuxlinks.com/vosk-offline-speech-recognition-toolkit/). Mallit vaihtelevat (hakutulos, https://huggingface.co/grimso/vosk-models/blob/main/README.md, peili). Jokainen malli on tarkistettava alkuperäisestä lähteestä, eikä suomen mallia löytynyt.
     - OBS Studio: GPL-2 (hakutulos, keskustelufoorumi https://obsproject.com/forum/threads/use-of-obs-studio-freely-in-a-commercial-environment.168536, ei virallinen lähde). GPL ei kiellä kaupallista käyttöä, mutta jakelu laukaisee velvoitteita (Inference). Tämä on lakimiehen tarkistettava.
     - obs-websocket: lisenssi ei vahvistettu (Gap).
5. Myynti 0 EUR:lla:
   - itch.io: oletus 10 % ja maksunvälittäjä 2,9 % + 0,30 USD (1d-kaytannot.md, kohta 1, hakutulos). Ei käynnistysmaksua. Payouts-minimi on ristiriitainen.
   - Gumroad: 10 % + 0,50 USD, Discover 30 % (1d-kaytannot.md ja 1d-vaihtoehdot.md, hakutulos). EU:n ja UK:n ALV Gumroadin kerättävä (1d-kaytannot.md, hakutulos).
   - Lemon Squeezy tai Paddle (merchant of record): 5 % + 0,50 USD per transaktio, Lemon Squeezy lisää 1,5 % kansainvälisistä myynneistä (hakutulos, https://resources.rework.com/tools/billing-revenue/paddle-vs-lemon-squeezy; Rework kertoo Lemon Squeezyn luvut vanhoista artikkeleista). Lisenssiavaimet sisäänrakennettuna Lemon Squeezyssä (hakutulos, Payhip-vertailu, https://payhip.com/blog/?p=6228).
   - Microsoft Store: rekisteröintimaksu on lähteiden mukaan 19 USD yksityishenkilölle ja 99 USD yritykselle vanhassa mallissa, mutta uudessa flow'ssa maksu on poistettu, ja sivut ovat ristiriitaisia (hakutulos, https://learn.microsoft.com/windows/uwp/publish/account-types-locations-and-fees). Yrityksen Oy:n kohdalla ei vahvistettu.
   - Koodin allekirjoitus: Microsoftin Artifact Signing (vanhalta nimeltään Trusted Signing), Basic-taso 9,99 USD/kk, 5 000 allekirjoitusta (hakutulos, https://azure.microsoft.com/en-us/pricing/details/artifact-signing/). Laskettu: noin 9,20 EUR/kk, noin 110 EUR/v. Oy:n kelpoisuutta ja maan rajoitusta ei tarkistettu (Gap). OV-varmenteen hinta ei löytynyt (Gap).
   - Ilman allekirjoitusta: SmartScreen-varoitus. Ei lähdettä tässä kierroksessa (unverified).
   - Päivitykset ilman asiakaskontaktia: ei tutkittu (Gap).
6. Hinta ja ostajat: katso kohta 6 alla.
7. Pääriski: ilmainen RecordThat tai Medal tekee saman, eikä ostajan halua ole osoitettu. Anti-cheat voi muuttua (PUBG ja Riot). Windows-testaus jää omistajalle.

### B. Hidastettu kohokohtaikkuna (omistajan esimerkki)

Idea: pieni ruutu näyttää viimeisimmän kohokohdan hidastettuna. Ruutu on erillinen ikkuna toisella näytöllä, ei pelin päällä.

1. Ilmaiset kilpailijat: Steamin klipin editori osaa leikata ja tallentaa (hakutulos, https://help.steampowered.com/faqs/view/23B7-49AD-4A28-9590). NVIDIA ja AMD toistavat tallennetun klipin omassa sovelluksessaan (hakutulos, kohta A). Hidastuksen toteutus ei ole tarkistettu kilpailijoissa (Gap). Aukko on kapea, koska hidastus on tavallinen mediasoitin- ja ffmpeg-toiminto (Inference).
2. Syy maksaa: ei vahvaa. Pelaaja voi tehdä saman VLC:llä tai ffmpeg:llä omalla koodilla (Inference).
3. Anti-cheat: matala, jos ikkuna on erillinen eikä piirrä pelin päälle eikä lue pelin muistia. Korkea, jos ikkuna näkyy pelin päällä, koska PUBG rankaisee luvattomia ohjelmia (hakutulos, kohta A).
4. Testaus: Linuxissa hidastus, ffmpeg-käsittely ja ikkunan logiikka ovat testattavissa (Inference). Windows-ikkuna ja sen näkyminen pelin päällä vain omistajalle.
5. Lisenssit ja 0 EUR: sama kuin A. Ffmpeg-lisenssi ei tarkistettu (Gap).
6. Hinta ja ostajat: katso kohta 6.
7. Pääriski: kopioitavissa päivissä, eikä ratkaise isoa ongelmaa.

### C. Chat-piikki kohokohtamerkitsijä (striimaajalle)

Idea: ohjelma seuraa chatin nopeaa kasvua ja merkitsee sen aikaleimalla ja tallentaa OBS:stä klipin. Ei kosketa pelin muistia.

1. Ilmaiset kilpailijat: Medal ja Eklipse tekevät AI- tai äänipohjaisia kohokohtia, mutta chat-piikkipohjaisesta tunnistuksesta ei löytynyt tietoa (Gap). Eklipse vaatii tilin (hakutulos, kohta A).
2. Syy maksaa: ei tarkistettu. Ei lähdettä.
3. Anti-cheat: matala, koska peliin ei kosketa. Twitchin ja YouTuben API:n käyttöehdot ja rajat eivät tarkistettu (Gap).
4. Testaus: Linuxissa chat-kuuntelu mock-datalla ja piikin laskenta. Oikea chat ja live vain omistajalle. Vaatii omistajan kanavan yhteyden, mikä on hänen päätöksensä.
5. Lisenssit ja 0 EUR: sama kuin A. Chat-kirjasto ei tarkistettu (Gap).
6. Hinta ja ostajat: katso kohta 6.
7. Pääriski: aukkoa ei ole todettu, ja se vaatii omistajan kanavan API-avaimet, joten tuotteen käyttöönotto on monimutkaisempi.

### D. Offline-pystyklippi tekstityksellä

Idea: ohjelma muuttaa pelin klipin pystykuvaksi (9:16) ja lisää tekstityksen paikallisesti. Tekstitys tehdään puhetunnistuksella (whisper.cpp).

1. Ilmaiset kilpailijat: CapCut ja Clipchamp tarjoavat tekstitystä ja muokkausta (hakutulos, https://www.capcut.com/fi-fi/resource/how-to-record-games-on-a-pc, myyjän sivu, ja https://clipchamp.com/fi/blog/how-to-make-gaming-highlight-video/). Automaattisen tekstityksen ehdot ja kielet eivät tarkistettu (Gap). Aukko on offline-toiminta, ilman pilveä, suomi ja englanti. Tämä on pieni aukko, koska ilmaiset työkalut tekevät osan (Inference).
2. Syy maksaa: ei vahvaa. Ajan säästö, jos tekstitys on hyvä. Ei todistettu.
3. Anti-cheat: nolla, koska tiedostoja käsitellään jälkikäteen eikä peliin kosketa.
4. Testaus: Linuxissa ffmpeg-leikkaus, SRT/ASS-tekstitys ja whisper.cpp CPU:lla ovat testattavissa (Inference). Hitaus ei ole mitattu (Gap). Windows-asennus vain omistajalle.
5. Lisenssit ja 0 EUR: whisper.cpp MIT (kohta A). Ffmpeg-lisenssi ei tarkistettu (Gap). Julkaisu 0 EUR (kohta A, 5).
6. Hinta ja ostajat: katso kohta 6.
7. Pääriski: tuote on tekijöille, ei pelaajille. Ostajan halua pelaajana ei ole todettu. Ilmaiset työkalut kattavat osan.

### E. Pelin sisäinen tilastoseuranta (muistin luku tai overlay)

Idea: overlay, joka näyttää pelin sisäisiä tilastoja (esim. pelaajan sijainti tai vastustajan tiedot) tai lukee pelin muistia.

1. Ilmaiset kilpailijat: Overwolf tunnistaa tapahtumia pelikohtaisilla integraatioilla (hakutulos, https://dev.overwolf.com/ow-native/guides/general-tech/auto-highlights-supported-games). PUBG:n tuki ei ole tarkistettu.
2. Syy maksaa: tämä antaisi pelissä edun, joten sitä ei hyväksytä.
3. Anti-cheat: korkea. PUBG rankaisee luvattomia ohjelmia (hakutulos, kohta A). Riot estää muistiin pääsyn tuntemattomille sovelluksille (hakutulos, kohta A). Tässä kohdassa ehdokas poistuu.
4. Testaus: ei hyväksytä.
5. 0 EUR: ei arvioitu.
6. Hinta ja ostajat: ei arvioitu.
7. Pääriski: anti-cheat-bannit omistajan tilille ja koko KYROBOT-brändiin. Poistettu.

### F. Kohokohtamerkit ja luvut YouTubeen (hotkey-merkit)

Idea: pikanäppäin lisää merkin striimiin, ja ohjelma kokoaa merkit luvuiksi tai aikajanaksi videoon.

1. Ilmaiset kilpailijat: Steamin Game Recording tukee aikajanan merkkejä, joiden pikanäppäimet lähteet antavat ristiriitaisesti (hakutulos, kohta A). OBS:ssä merkki-ominaisuus ei ole tarkistettu (Gap). Aukko on pieni.
2. Syy maksaa: ei vahvaa. Luvut voi tehdä käsin.
3. Anti-cheat: matala. Ei kosketa peliin.
4. Testaus: Linuxissa aikaleimojen muunto ja luvut ovat testattavissa (Inference). Oikea merkkien lisäys vain omistajalle.
5. Lisenssit ja 0 EUR: ei lisäkuluja tunnettuja (Inference).
6. Hinta ja ostajat: katso kohta 6.
7. Pääriski: pieni ongelma, helppo kopioida.

## Vertailutaulukko

| Ehdokas | Kilpailijan aukko | Kopiotesti (kopioi ilmainen työkalu, inference) | Anti-cheat-riski | Testattavissa agenteilla | 0 EUR | Ostajat tarvitaan (kohta 6, 9,99 USD) |
|---|---|---|---|---|---|---|
| A. Ääninen paikallinen klipin tallennus | Kapea: tilitön, offline, ei NVIDIAa tai AMD:tä. RecordThat ja Medal osittain | Viikkoja, RecordThat on jo olemassa | Matala (OBS-pyyntö, ei muistia) | Kyllä Linuxissa, Windows omistajalle | Kyllä | 544/kk |
| B. Hidastettu kohokohtaikkuna | Kapea, ei tarkistettu | Päiviä | Matala, jos erillinen ikkuna | Kyllä, ikkunan osa omistajalle | Kyllä | 544/kk |
| C. Chat-piikki merkitsijä | Ei tarkistettu (Gap) | Viikkoja (inference) | Matala, API-ehdot tarkistamatta | Osittain, live vain omistajalle | Kyllä | 544/kk |
| D. Offline-pystyklippi tekstityksellä | Kapea, ilmaiset CapCut ja Clipchamp kattavat osan | Päiviä | Nolla | Kyllä Linuxissa | Kyllä | 544/kk |
| E. Pelin sisäinen tilastoseuranta | Ei hyväksytä | Ei arvioitu | Korkea, PUBG ja Riot | Ei | Ei arvioitu | Ei arvioitu |
| F. Hotkey-merkit ja luvut | Pieni, Steamissa jo merkit | Päiviä | Matala | Kyllä Linuxissa | Kyllä | 544/kk |

## Top 2

1. A. Ääninen paikallinen klipin tallennus. Perustelu: aukko on kapea, mutta todellinen (tilitön ja offline). Anti-cheat-riski on matala, koska tool ei kosketa peliä. Agentit voivat rakentaa ja testata suurimman osan Linuxissa. Ei rahaa ennen julkaisua.
2. D. Offline-pystyklippi tekstityksellä. Perustelu: nolla anti-cheat-riskiä, täysin testattavissa Linuxissa, ja aukko on offline-suomi, joka ei ole tarkistettu kattavasti. Heikkous: kohde ei ole pelaaja vaan tekijä, eli oletus "katsoja on pelaaja" ei päde.

Jos A:n Windows-testi epäonnistuu tai PUBG:n kanta muuttuu, C on seuraava (Inference). Sen aukkoa ei ole tarkistettu.

## Onko tavoite realistinen

Tavoite: 5 000 EUR/kk brutto, ALV 0, ennen maksuja, 15.6.2027 mennessä. Ei oletettuja katsojalukuja.

Laskelma (kurssi 1 EUR = 1,0855 USD, annettu tehtävässä):
- 9,99 USD = 9,20 EUR (9,99 / 1,0855 = 9,2031). 5 000 / 9,2031 = 543,3, eli 544 ostajaa kuukaudessa.
- 4,99 USD = 4,60 EUR (4,99 / 1,0855 = 4,5968). 5 000 / 4,5968 = 1 087,7, eli 1 088 tilaajaa kuukauden lopussa ennen irtisanomisia (kuukausitilaus).
- 19,99 USD = 18,42 EUR. 5 000 / 18,4155 = 271,5, eli 272 ostajaa kuukaudessa.
- 29,99 USD = 27,63 EUR. 5 000 / 27,6278 = 181,0, eli 181 ostajaa kuukaudessa.
- Maksut vähentävät nettoa: 9,99 USD:lla Gumroad (10 % + 0,50 USD) antaa noin 8,49 USD nettona (laskettu, 1d-kaytannot.md). Lemon Squeezy tai Paddle (5 % + 0,50 USD) antaa noin 8,99 USD (laskettu, Rework). Tavoite on brutto, joten bruttomäärä on sama, mutta tilitys on pienempi.

Arvio: 544 maksavaa ostajaa kuukaudessa uudelle, todistamattomalle työkalulle ei ole realistista ilman todistettua kysyntää (Inference). 1d-kaytannot.md mainitsee saman 543 kpl kuukaudessa testin tavoitteena, ja se on jo todettu ei-todistetuksi (1d-kaytannot.md, kohta 6). Tavoitteen tarkistus vaatii ensin myynnin testin, jolla on 0 EUR:n kustannus.

Yhteenveto: ei realistinen nykyisellä näytöllä. Testi kannattaa ennen kuin tavoitetta arvioidaan uudelleen (Inference).

## Sources

1. BGR, Nvidia Instant Replay not working (Alt+F10), https://www.bgr.com/2222483/5-solutions-nvidia-instant-replay-issues/ (hakutulos) (accessed 2026-12-16)
2. NVIDIA, ShadowPlay, https://www.nvidia.co.uk/geforce/geforce-experience/shadowplay/ (hakutulos) (accessed 2026-12-16)
3. AMD, Support article DH-023 (ReLive hotkeys), https://www.amd.com/en/resources/support-articles/faqs/dh-023.html (hakutulos) (accessed 2026-12-16)
4. PCWorld, AMD ReLive review, https://www.pcworld.com/article/3319476/gaming/amd-relive-review.html (hakutulos) (accessed 2026-12-16)
5. Steam Support, Game Recording, https://help.steampowered.com/faqs/view/23B7-49AD-4A28-9590 (hakutulos) (accessed 2026-12-16)
6. Medal, How to clip on PC, https://medal.tv/learn/how-to-clip-on-pc (hakutulos) (accessed 2026-12-16)
7. Toolradar, Medal pricing (kolmannen osapuolen), https://toolradar.com/tools/medal-tv/pricing (hakutulos) (accessed 2026-12-16)
8. Eklipse, Clip gameplay on PC with voice command, https://blog.eklipse.gg/eklipse-news-and-guide/clip-gameplay-pc-eklipse-command.html (hakutulos) (accessed 2026-12-16)
9. Overwolf support, Outplayed quick set-up guide, https://support.overwolf.com/support/solutions/articles/9000268210-outplayed-quick-set-up-guide (hakutulos) (accessed 2026-12-16)
10. Overwolf developer, Auto highlights supported games, https://dev.overwolf.com/ow-native/guides/general-tech/auto-highlights-supported-games (hakutulos) (accessed 2026-12-16)
11. RecordThat (GitHub-peili), https://fr.github.com/JESIII/RecordThat (hakutulos, ei virallinen repo) (accessed 2026-12-16)
12. obs-websocket SaveReplayBuffer (goobs-dokumentaatio, v4), https://beta.pkg.go.dev/github.com/andreykaipov/goobs@v0.6.0/api/requests/replay_buffer (hakutulos) (accessed 2026-12-16)
13. OBS forum, replay file name request, https://obsproject.com/forum/threads/websocket-replay-file-name.171953/ (hakutulos) (accessed 2026-12-16)
14. PUBG, Dev Letter (anti-cheat, third-party programs), https://pubg.com/news/10338 (hakutulos, sivu ei avautunut) (accessed 2026-12-16)
15. PC Gamer, PUBG bans and ReShade block (2018), https://www.pcgamer.com/pubg-banned-over-1-million-players-in-january-new-anti-cheat-measures-block-reshade (hakutulos, vanha) (accessed 2026-12-16)
16. DSOGaming, PUBG ReShade and ShadowPlay block (2018), https://www.dsogaming.com/news/playerunknowns-battlegrounds-wont-work-with-reshade-installed-may-also-block-nvidia-shadowplay (hakutulos, vanha) (accessed 2026-12-16)
17. Riot Games support, Game memory access removed for third-party apps, https://support.riotgames.com/ar-ae/riot/performance/game-memory-access-removed-for-third-party-apps (hakutulos) (accessed 2026-12-16)
18. Riot Games, Vanguard FAQ, https://www.riotgames.com/en/DevRel/vanguard-faq (hakutulos) (accessed 2026-12-16)
19. whisper.cpp (ggml-org), https://github.com/ggml-org/whisper.cpp (hakutulos) (accessed 2026-12-16)
20. Debian, whisper.cpp README (MIT-merkintä), https://sources.debian.org/src/whisper.cpp/1.8.2%2Bdfsg-2/README.md (hakutulos) (accessed 2026-12-16)
21. LinuxLinks, Vosk offline speech recognition toolkit, https://www.linuxlinks.com/vosk-offline-speech-recognition-toolkit/ (hakutulos) (accessed 2026-12-16)
22. Hugging Face, Vosk models README (peili), https://huggingface.co/grimso/vosk-models/blob/main/README.md (hakutulos) (accessed 2026-12-16)
23. OBS forum, Use of OBS Studio freely in a commercial environment, https://obsproject.com/forum/threads/use-of-obs-studio-freely-in-a-commercial-environment.168536 (hakutulos, foorumi) (accessed 2026-12-16)
24. Microsoft Azure, Artifact Signing pricing, https://azure.microsoft.com/en-us/pricing/details/artifact-signing/ (hakutulos) (accessed 2026-12-16)
25. Microsoft Learn, Account types, locations, and fees, https://learn.microsoft.com/windows/uwp/publish/account-types-locations-and-fees (hakutulos, ristiriitainen) (accessed 2026-12-16)
26. Rework, Paddle vs Lemon Squeezy 2026, https://resources.rework.com/tools/billing-revenue/paddle-vs-lemon-squeezy (hakutulos) (accessed 2026-12-16)
27. Payhip, Lemon Squeezy and license keys (vertailu), https://payhip.com/blog/?p=6228 (hakutulos) (accessed 2026-12-16)
28. CapCut, How to record games on PC (suomeksi), https://www.capcut.com/fi-fi/resource/how-to-record-games-on-a-pc (hakutulos, myyjän sivu) (accessed 2026-12-16)
29. Clipchamp, How to make a gaming highlight video (suomeksi), https://clipchamp.com/fi/blog/how-to-make-gaming-highlight-video/ (hakutulos, myyjän sivu) (accessed 2026-12-16)
30. Guru99, Parhaat ilmaiset pelin tallennusohjelmistot (suomeksi), https://www.guru99.com/fi/best-game-recording-software.html (hakutulos, ei käytetty väitteisiin) (accessed 2026-12-16)
31. Tuote-5k 1d, käytännöt (itch.io, Gumroad, fees, VAT), /home/user/taitomaatti/work/tuote-5k/1d-kaytannot.md (kohdat 1, 3, 5, 6) (accessed 2026-12-16)

## Gaps

- Yhtään suomenkielistä lähdettä ei löytynyt kilpailijoille, anti-cheat-ehdoille, lisensseille, veroille tai Oy:n tunnistautumiselle (no Finnish source found).
- pubg.com ja support.riotgames.com eivät ratkeneet tästä ympäristöstä, joten PUBG:n ja Riotin lähteet ovat hakutuloksia. Ne on tarkistettava avaamalla sivut omassa verkossa, kun domain on sallittu.
- PUBG:n nykyinen kanta kolmannen osapuolen tallennus- ja overlay-työkaluihin ei ole tarkistettu. Vanhat 2018-tiedot ShadowPlaysta ja ReShadesta ovat vanhentuneita.
- BattlEyen ja Easy Anti-Cheatin omat politiikat eivät löytyneet. Ei lähdettä.
- PUBG:n täydet käyttöehdot (ToS) eivät löytyneet, joten overlayn ja tallennuksen sallittavuus on vahvistamatta.
- Medalin ja Eklipsen tarkat hinnat ja ominaisuudet ovat kolmannen osapuolen ja myyjän lähteistä.
- RecordThatin lisenssi, offline-toiminta ja ylläpito eivät vahvistuneet. Repo on peili, ei virallinen.
- obs-websocketin v5-protokolla ja lisenssi eivät vahvistuneet. Dokumentaatio oli v4:stä.
- Vosk-mallien lisenssit ja suomenkielinen malli eivät vahvistuneet (alphacephei.com ei tarkistettu).
- whisper.cpp:n CPU-nopeus ilman GPU:ta ei ole mitattu.
- Chat-piikki-ehdokkaan kilpailijat ja Twitch/YouTube API-ehdot eivät tarkistettu.
- Steamin ja OBS:n merkintäominaisuuksien pikanäppäimet ovat ristiriitaiset lähteissä.
- Microsoft Storen maksu on ristiriitainen (19 USD, 99 USD tai maksuton). Yrityksen kohdalla ei vahvistettu.
- Artifact Signingin kelpoisuus Suomessa tai Oy:lle ei tarkistettu. OV-varmenteen hinta ei löytynyt. SmartScreen-vaikutus ilman allekirjoitusta ei lähdettä.
- Lemon Squeezyn 1,5 % kansainvälinen lisä ja hinnat ovat Rework-artikkelin varassa, joka kertoo luvut vanhoista lähteistä.
- Lisenssiavainten ja päivitysten toteutus ilman asiakaskontaktia ei tutkittu.
- Kysyntää ei ole mitattu. Ei yhtään lukua tai näyttöä ostajien halusta pelaajilta.
- Pelaajien maksuhalukkuus ja oman AI:n korvattavuus ovat päätelmiä, ei lähteitä.
- Budjetti 18 hakua käytettiin lähes kokonaan, joten PUBG:n ja Riotin sivut, Easy Anti-Cheat, BattlEye ja OBS:n virallinen obs-websocket-dokumentaatio jäivät tarkistamatta.
