# Tuote-5k, vaihe 1f, askel 1b: kysyntälähtöinen haku pelaajille

Päivä: 2026-12-16. Tämä kierros: 20 verkkohakua (budjetti 20), 0 EUR. Yhtäkään sivua ei avattu, koska useimmat isännät eivät ratkea tästä ympäristöstä, joten kaikki väitteet ovat hakutulosten tekstejä. Ne on merkitty "(hakutulos)". Kukaan ei rekisteröitynyt, julkaissut tai ottanut yhteyttä. Kiellettyä ei tehty: omia tilejä ei katsottu.

Ei clip-tallennusta eikä hidastettuja kohokohtia. Ehdokas C5 koskee chat-viestin näyttöä, ei klippiä.

## Lyhyesti

- Top 2: 1. PUBG-kohtainen tähtäin- ja herkkyysharjoittelija Steam-ohjelmistona (C1). 2. PUBG-otteluarkisto, joka säilyttää ottelut yli 14 päivää (C2).
- Vahvin kysyntäsignaali: Steamissa on maksullisia tähtäintreenaajia, jotka mainitsevat PUBG:n, ja niillä on arvosteluja. Aim Trainer Pro -sivulla on 118 arvostelua (hakutulos). Arvostelumäärä ei ole myyntilukua.
- Suurin aukko: yhtään lukua ei löytynyt siitä, kuinka monta PUBG-pelaajaa maksaa tällaisesta, ja yhtään suomenkielistä lähdettä ei löytynyt yhdellekään kohdalle (no Finnish source found). Lisäksi PUBG:n täydet käyttöehdot eivät löytyneet, joten kaupallinen käyttö jää vahvistamatta.

## Ranking rule

1. Ehdokas poistetaan, jos anti-cheat-riski on korkea: muistin luku, overlay pelin päällä tai syötteen simulointi.
2. Ehdokkaat pisteytetään tässä järjestyksessä:
   (a) sopivuus omistajan yleisöön: PUBG-pelaajat ja PC-pelaajat, jotka katsovat striimejä;
   (b) maksamiseen viittaava kysyntäsignaali, jolla on lähde (maksullinen myynti ja arvostelut ovat parempi signaali kuin pelkkä ilmainen työkalu);
   (c) aukko ilmaisiin työkaluihin, tarkistettu;
   (d) kopiotesti: voiko ostaja tehdä saman ilmaisilla työkaluilla tai omalla AI:lla;
   (e) testattavuus Linuxissa ja 0 EUR:n käynnistys.
3. Ehdokas, jonka kysyntä tai aukko on tarkistamatta, sijoittuu alemmas kuin ehdokas, jonka kysyntä on tarkistettu, vaikka muut ominaisuudet olisivat samat.

## Ehdokkaat

### C1. PUBG-kohtainen tähtäin- ja herkkyysharjoittelija (Steam-ohjelmisto)

- Kysyntäsignaali: Steamissa on maksullisia tähtäintreenaajia. Aim Master kuvaa itsensä tähtäintreenaajaksi erityisesti PUBG:lle, ja sen arvostelut ovat "Mostly Positive", 41 arvostelua (hakutulos, https://store.steampowered.com/app/915540, sovellus-ID:n yhteys sivuun ei varmistettu). Aim Trainer Pro listaa PUBG:n tuetuksi peliksi, arvostelut "Mixed", 118 kpl (hakutulos, sama lähde, ID ei varmistettu). Aim Trainer on hinnoiteltu 1,99 USD:ksi, esittelytarjous 1,19 USD (hakutulos, https://store.steampowered.com/app/773390, ID ei varmistettu). Digital Trends kertoo Steamin ohjelmisto-osion hyötyohjelmien olevan maksullisia, 2-40 USD (hakutulos, https://digitaltrends.com/computing/steam-apps-for-pc-gamers). Ohjelmisto-tagi on SteamDB:ssä (hakutulos, https://steamdb.info/tag/8013).
- Aukko: Aim Trainerin automaattinen herkkyyden tuonti tukee vain VALORANT, CS2 ja Apex Legends (hakutulos). Aim Trainer Pro vaatii herkkyyden käsin. Aimlabs on ilmainen ja tukee yli 400 FPS-peliä, mutta PUBG ei mainittu hakutuloksissa (hakutulos, https://store.steampowered.com/app/824270). Harjoitusmoodien PUBG-kohtaisia rekyylikuvioita ei tarkistettu (Gap).
- Miksi pelaaja maksaisi: Inference: pieni summa (alle 2 USD) harjoittelusta ennen matsia ja herkkyyden muuntamisesta omaan hiireen. Ei mitattu.
- Kopiotesti: Inference: ilmainen Aimlabs tai maksuton työkalu antaa yleisen harjoituksen. Oma AI voi laskea herkkyyden muunnoksen, mutta ei tuota harjoitusta. Kopioiminen on helppoa, jos PUBG-dataa ei tarvita. PUBG-data on vaikein osa, ja sitä ei ole tarkistettu.
- Anti-cheat ja pelin ehdot: Matala riski, jos harjoittelija on erillinen ikkuna ja lukee vain pelaajan syötteen. Ei lue pelin muistia eikä piirrä overlayta pelin päälle (Inference). PUBG:n kehittäjän kirjeen mukaan luvattomat kolmannen osapuolen ohjelmat rankaistaan (ks. 1f-vaihtoehdot.md, lähde 14, sivu ei avautunut). Ehdokas ei lue pelin asetustiedostoja, koska se on riski, jota ei ole tarkistettu (Inference).
- Miten agentit rakentavat ja mitä omistaja testaa: Agentit Linuxissa: harjoitusmoottori, herkkyyden muunnos cm/360-muotoon (laskenta, yksikkötestit), tulosloki ja käyttöliittymän testit. Omistaja Windowsissa: rekyylin tuntu pelissä, toimivuus PUBG:n kanssa ja Steam-buildi. Tarkistettava: PUBG:n nykyinen versio ja rekyylidata (Gap).
- Myyntikanava, maksut ja aloituskulut: Steam Software. Steamworks: 100 USD (tai vastaava) per uusi sovellus, palautettava myöhemmin, kun bruttotuotto ylittää 1 000 USD (hakutulos, https://partner.steamgames.com/doc/gettingstarted/appfee). Laskettu: 100 USD = 92,12 EUR (kurssi 1 EUR = 1,0855 USD). Myyjän osuus 30 % (Steam Page Analyzer, hakutulos, https://www.steampageanalyzer.com/blog/steam-direct-fee-explained, ei varmistettu Valven sopimuksesta). Arvonlisävero: ei tietoa, onko hinta ALV-sisältöinen (unverified).
- Ostajat kuukaudessa 5 000 EUR:lla: hinnalla 1,99 USD 2 728 kpl brutto, ennen Steamin osuutta ja veroja (laskettu). Jos 30 % osuus pätee, 3 897 kpl (laskettu, osuus unverified).
- Pääriski: hinta on alhainen, joten ostajia tarvitaan paljon. Digital Trends kertoo, että Steam löytää ohjelmistot huonosti (hakutulos). PUBG:n päivitykset voivat muuttaa rekyyliä, jolloin data vanhenee.

### C2. PUBG-otteluarkisto ja pelaajaraportti (API)

- Kysyntäsignaali: PUBG Lookup tekee ottelukohtaisen raportin virallisista telemetriatiedostoista ja neuvoo lisäämään ottelun suosikkeihin, jos sitä halutaan säilyttää API-ikkunaa pidempään (hakutulos, https://pubglookup.com/faq). Stats Tracker for PUBG on ilmainen App Store -sovellus, joka käyttää virallista API:a (hakutulos, https://apps.apple.com/app/id1397103813). Overwolfin PUBG-sivulla on noin 18 sovellusta, kuten ilmainen Statsly ja Ouch (hakutulos, https://www.overwolf.com/browse-by-game/pubg). Overwolf kertoo maksaneensa luojille 300 miljoonaa USD vuonna 2025 (hakutulos, https://en.wikipedia.org/wiki/Overwolf, Wikipedia-väite, yritys itse raportoi). Yksittäisen PUBG-sovelluksen maksamisesta ei löytynyt lukua.
- Aukko: PUBG:n API säilyttää ottelut 14 päivää (hakutulos, https://documentation.pubg.com/en/telemetry.html ja https://documentation.pubg.com/en/matches-endpoint.html). Kun ottelut tallennetaan automaattisesti, pelaaja saa oman pitkän historian. Aukko on osittainen, koska PUBG Lookup ja Stats Tracker kattavat osan (Inference).
- Miksi pelaaja maksaisi: Inference: pitkä historia ja trendit, kun ottelut katoavat 14 päivässä. Ei todennettu maksuhalukkuutta.
- Kopiotesti: Inference: pelaaja voi kirjoittaa oman tallentimen, jos osaa koodata, ja PUBG Lookupissa on jo suosikkitoiminto. Oma AI ei hae telemetriaa ilman koodia.
- Anti-cheat ja pelin ehdot: Ei kosketa peliin, lukee julkista dataa. Telemetria-tiedostoihin pääsee ilman API-avainta, kun linkki on ottelusta (hakutulos, https://documentation.pubg.com/en/telemetry.html). Oletusrajoitus 10 pyyntöä minuutissa, korotus pyydettävissä (hakutulos, https://documentation.pubg.com/en/rate-limits.html). PUBG FAQ: datan saa käyttää ToS:n mukaan, mutta ei kilpailevan API:n rakentamiseen (hakutulos, https://developer.pubg.com/faq). Täydet ToS eivät löytyneet, joten kaupallinen käyttö on vahvistamatta (Gap).
- Miten agentit rakentavat ja mitä omistaja testaa: Agentit Linuxissa: telemetriatiedostojen jäsennys esimerkkidatalla, pyyntöjonon rate limit -käsittely, tallennus, raportin luonti ja testit ilman verkkoa (Inference). Omistaja: oma API-avain ja omat ottelut. Windowsia ei tarvita.
- Myyntikanava, maksut ja aloituskulut: Overwolf-sovellus, jossa tilaus tai mainokset. Overwolfin mukaan oma osuus on 20-30 % (hakutulos, https://support.overwolf.com/support/solutions/articles/9000176825-what-is-overwolf-). Tilaukset kulkevat Tebexin kautta (hakutulos, https://dev.overwolf.com/ow-native/monetization/subscriptions/overview). Maksuehdot: 60 päivän viive ja 200 USD minimi (hakutulos, https://dev.overwolf.com/assets/files/payment-process-non-israeli-partners-5e836e3bac5ae464f6c65fb48ecbefb6.pdf, ei avattu, ei varmistettu Oy:lle). Vaihtoehto: oma verkkosivu, jossa Lemon Squeezy 5 % + 0,50 USD (ks. 1f-vaihtoehdot.md, kohta 5). Aloituskulut: 0 EUR Overwolfissa, ei tarkistettu.
- Ostajat kuukaudessa 5 000 EUR:lla: 4,99 USD tilaukselle 1 088 tilaajaa (laskettu, ks. 1f-vaihtoehdot.md, kohta "Onko tavoite realistinen"). Ennen Overwolfin osuutta ja veroja. ALV: ei vahvistettu.
- Pääriski: ilmaiset työkalut kattavat peruskäytön, joten maksuhalukkuus ei ole todettu. API-ehdot ja Overwolfin maksuehdot ovat osittain tarkistamatta.

### C3. Discord-tiimin tilastobotti (Premium App)

- Kysyntäsignaali: Discordin Premium Apps -malli tukee käyttäjä- ja palvelintilauksia, kertaostoja ja kauppasivuja (hakutulos, https://docs.discord.com/developers/platform/app-monetization). Premium Apps on saatavilla US-, UK- ja EU-kehittäjille (hakutulos, https://support-dev.discord.com/hc/es/articles/23810643331735-Premium-Apps-Required-Support-for-Monetizing-Apps). Pelaajien kysyntää PUBG-tiimin tilastoille ei löytynyt (ei näyttöä löytynyt).
- Aukko: PUBG-tiimin tilastot Discord-palvelimella: ei löytynyt tuotetta hakutuloksista. Tilastotyökalut ovat yksilötasolla (hakutulos, C2).
- Miksi pelaaja maksaisi: kysyntää ei todettu, joten arvio ei ole mahdollinen.
- Kopiotesti: Inference: tiimi voi rakentaa oman botin PUBG API:lla, kuten C2:ssa.
- Anti-cheat ja pelin ehdot: Ei kosketa peliin. API-rajat ja ehdot kuten C2.
- Miten agentit rakentavat ja mitä omistaja testaa: Agentit Linuxissa: botin logiikka mock-palvelimella (Inference). Omistaja: Discord-palvelin ja tili, mikä on hänen päätöksensä ja jota ei ole tehty.
- Myyntikanava, maksut ja aloituskulut: Discord Premium Apps. Kauppapalkkiot ovat Monetization Termsissä, jota ei avattu (Gap).
- Ostajat kuukaudessa 5 000 EUR:lla: ei hintaa, ei laskettu.
- Pääriski: kysyntää ei ole todettu, ja Discordin maksumalli on monimutkainen pienelle kehittäjälle (Inference).

### C4. Katsojan ottelunäkymä Twitch-laajennuksena

- Kysyntäsignaali: Twitchin Bits-laajennukset tuottavat kehittäjille tuloja. Lanseerauksessa jako oli 80 % luojalle ja 20 % kehittäjälle (hakutulos, https://techcrunch.com/2018/04/23/twitchs-creators-and-developers-gain-a-new-revenue-stream-with-launch-of-bits-in-extensions, nykytilanne ei vahvistettu). Twitchin kehittäjäsivun mukaan yli 64 % kehittäjistä, joilla Bits-ominaisuus oli käytössä, ansaitsi vuonna 2024 (hakutulos, https://dev.twitch.tv/). Ottelutilastoille on kysyntää, koska PUBG Lookup ja tracker-sivut ovat olemassa (hakutulos, C2).
- Aukko: katsojalle näkyvä striimaajan viimeisin ottelu Twitchin sisällä: ei löytynyt tuotetta, mutta haku ei ollut tarkka (Gap).
- Miksi katsoja maksaisi: Inference: katsoja tukee striimaajaa Bitsillä. Ei todennettu.
- Kopiotesti: Inference: muut kehittäjät voivat tehdä saman. Laajennus on helpompi kopioida kuin C2.
- Anti-cheat ja pelin ehdot: Ei peliin kosketusta. Telemetria viivästyy noin 2-10 minuuttia (kolmannen osapuolen FAQ, hakutulos, https://pubglookup.com/faq).
- Miten agentit rakentavat ja mitä omistaja testaa: Agentit Linuxissa: laajennuksen taustapalvelu ja datankäsittely (Inference). Twitchin hyväksyntäprosessi ja laajennuksen tarkistus eivät ole tarkistettuja (Gap).
- Myyntikanava, maksut ja aloituskulut: Twitch Bits -malli. Kehittäjän osuus epävarma (ks. yllä).
- Ostajat kuukaudessa 5 000 EUR:lla: ei hintaa, ei laskettu.
- Pääriski: toimii vain Twitchissä, ja omistaja striimaa myös muualla (Kick, YouTube, TikTok). Kehittäjän osuus on epävarma.

### C5. Chat-viestin näyttö striimissä moderaattorin valinnalla

- Kysyntäsignaali: OBS-foorumilla on ketju, jossa kysytään työkalua, jolla moderaattori valitsee chat-kommentin ja näyttää sen tekstinä livekuvassa (hakutulos, https://obsproject.com/forum/threads/any-tool-to-read-comments-on-youtube-etc-and-allow-moderator-to-choose-a-comment-to-highlight-as-text-overlay-on-live-video.119345, päivämäärä ei nähty). StreamYard ja ECAMM Live tekevät tämän (hakutulos, https://streamyard.com/blog/stream-highlights-generator). Yhden ketjun perusteella ei voi puhua toistuvasta kysynnästä.
- Aukko: OBS-pohjainen ilmainen ratkaisu ei löytynyt hakutuloksista (Gap).
- Miksi pelaaja maksaisi: ei pelaaja vaan striimaaja maksaisi. Ei hintasignaalia.
- Kopiotesti: Inference: OBS:n tekstilähde ja skripti voivat tehdä osan. StreamYard tekee jo saman.
- Anti-cheat ja pelin ehdot: Ei peliin kosketusta. Platform-chat-API:n ehdot (Kick, YouTube, TikTok) eivät tarkistettu (Gap).
- Miten agentit rakentavat ja mitä omistaja testaa: Agentit Linuxissa: chat-jäsennys mock-datalla ja tekstin muotoilu (Inference). Oikea chat ja live vain omistajalle.
- Myyntikanava, maksut ja aloituskulut: ei päätetty.
- Ostajat kuukaudessa 5 000 EUR:lla: ei hintaa, ei laskettu.
- Pääriski: kilpailija on jo olemassa, kysyntää ei ole todettu, ja chat-API:t eroavat alustoittain.

### C6. Aseiden ja loadoutien analyysi PUBG-patcheihin

- Kysyntäsignaali: yhteisön Power BI -työkalu suodattaa ammuksen ja aseen mukaan (hakutulos, https://community.fabric.microsoft.com/t5/Data-Stories-Gallery/PUBG-Power-BI-Tool/m-p/444501, ajankohta vanha). Gosu.AI kuvasi henkilökohtaisia suosituksia (sponsoroitu artikkeli, noin 2019-2020, hakutulos, https://vip-develop.dotesports.com/?p=101940). Tuoretta maksullista aseanalyysiä ei löytynyt.
- Aukko: tuore, maksullinen aseanalyysi, joka päivittyy patcheihin: ei löytynyt (Gap, ei näyttöä).
- Miksi pelaaja maksaisi: ei todettu.
- Kopiotesti: korkea. Pelaaja voi kysyä AI:lta tai lukea wikin. Inference.
- Anti-cheat ja pelin ehdot: ei peliin kosketusta, jos data on julkista tai käsin syötettyä (Inference).
- Miten agentit rakentavat ja mitä omistaja testaa: hyvin testattavissa Linuxissa, koska data on tiedostoja (Inference). Dataa ei ole haettu (Gap).
- Myyntikanava: Gumroad tai itch.io (ks. 1d-kaytannot.md). Maksut ja ehdot kuten 1d:ssä.
- Ostajat kuukaudessa 5 000 EUR:lla: ei hintaa. Jos hinta olisi 4,99 USD, 1 088 kpl (laskettu, sama kuin C2).
- Pääriski: AI kopioi, ja data vanhenee patcheissa.

## Vertailutaulukko

| Ehdokas | Kysyntäsignaali (lähde) | Sopivuus PUBG- ja striimikatsojalle | Aukko ilmaisiin | Kopiotesti (inference) | Anti-cheat-riski | Testattavissa Linuxissa | Käynnistys ja kulut | Ostajat/kk 5 000 EUR | Pääriski |
|---|---|---|---|---|---|---|---|---|---|
| C1. PUBG-tähtäinharjoittelija | Steam: 41 ja 118 arvostelua (hakutulos) | Korkea | Osittainen, PUBG-data ei tarkistettu | Keskitaso | Matala (inference) | Kyllä, osa | 100 USD (92,12 EUR) Steam Direct, palautuu | 2 728 (1,99 USD, brutto) | Hinta alhainen, rekyylidata |
| C2. PUBG-otteluarkisto | PUBG Lookup, Stats Tracker, Overwolf (hakutulos) | Keskitaso-korkea | Osittainen, 14 pv API-raja (virallinen) | Keskitaso | Matala, API-rajat, ToS ei tarkistettu | Kyllä | 0 EUR Overwolf, maksuehdot epävarmat | 1 088 (4,99 USD) | Ilmaiset kattavat peruskäytön |
| C3. Discord-tiimin tilastobotti | Ei näyttöä löytynyt | Keskitaso | Ei löytynyt | Korkea (inference) | Matala | Kyllä, osa | Discord, palkkiot ei tarkistettu | Ei laskettu | Ei kysyntää todettu |
| C4. Katsojan ottelunäkymä Twitchissä | Twitch Bits, 64 % (hakutulos) | Keskitaso, vain Twitch | Ei löytynyt, haku rajallinen | Keskitaso | Matala | Osittain | Twitch-hyväksyntä ei tarkistettu | Ei laskettu | Vain Twitch, osuus epävarma |
| C5. Chat-viestin näyttö | OBS-foorumi (yksi ketju) | Keskitaso, ei PUBG | Ei löytynyt ilmaiseksi | Korkea, StreamYard tekee | Nolla pelille | Kyllä, osa | ei päätetty | Ei laskettu | Kilpailija olemassa |
| C6. Aseanalyysi patcheihin | Power BI (vanha), Gosu.AI (vanha) | Keskitaso | Ei löytynyt tuoretta | Korkea | Matala | Kyllä | Gumroad tai itch, 0 EUR | Ei laskettu (4,99 USD: 1 088) | AI kopioi, data vanhenee |

## Ranking

Ranking rule kohdan mukaan:
1. Kaikki ehdokkaat jäivät, koska anti-cheat-riski on matala tai nolla. Mikään ei käytä muistia, overlayta pelin päällä tai syötteen simulointia.
2. Sopivuus PUBG- ja striimikatsojiin: C1 ja C2 ovat PUBG-pelaajille, C3 tiimeille, C4 ja C5 striimaajille, C6 pelaajille, joilla on tiedon tarvetta.
3. Kysyntäsignaali: C1 on ainoa, jolla on maksullinen myynti ja arvosteluja (hakutulos). C2:n kysyntä on ilmainen. C3, C5 ja C6 eivät ole todennettuja.

## Top 2

1. C1. PUBG-kohtainen tähtäin- ja herkkyysharjoittelija. Vahvin kysyntäsignaali: Steamin maksullisissa tähtäintreenaajissa on PUBG-merkintöjä ja arvosteluja (Aim Trainer Pro, 118 kpl, hakutulos). Aukko on osittainen, koska PUBG-kohtainen herkkyyden tuonti puuttuu ainakin yhdeltä kilpailijalta (hakutulos). Anti-cheat on matala, ja Linuxissa voi rakentaa suurimman osan. Suurin riski on hinta.
2. C2. PUBG-otteluarkisto. Vahvin kysyntäsignaali: PUBG:n API säilyttää ottelut 14 päivää (virallinen dokumentaatio), ja PUBG Lookup neuvoo tallentamaan ottelut erikseen (hakutulos). Aukko on osittainen, koska ilmaiset työkalut on jo olemassa. Anti-cheat on matala, mutta ehdot eivät ole tarkistettuja.

Omistajan testi, joka ei maksa: avaa Aim Master ja Aim Trainer Pro omalla tilillään ja vertaa PUBG-asetuksia. C2:ssa omistaja voi pyytää yhden ottelun telemetriatiedoston omalla API-avaimellaan ja katsoa, mitä ilmaiset työkalut näyttävät.

Jos PUBG:n ToS estää kaupallisen käytön, C2 putoaa ja C1 jää ensimmäiseksi (Inference).

## Sources

1. Steam store, Aim Master (hakutulos), https://store.steampowered.com/app/915540 (accessed 2026-12-16)
2. Steam store, Aim Trainer -sovellukset (hakutulos, ID ei varmistettu), https://store.steampowered.com/app/773390 (accessed 2026-12-16)
3. Steam store, Aimlabs (hakutulos), https://store.steampowered.com/app/824270 (accessed 2026-12-16)
4. Digital Trends, Steam apps for PC gamers (hakutulos), https://digitaltrends.com/computing/steam-apps-for-pc-gamers (accessed 2026-12-16)
5. SteamDB, tag Software (hakutulos), https://steamdb.info/tag/8013 (accessed 2026-12-16)
6. Steamworks, App fee (hakutulos), https://partner.steamgames.com/doc/gettingstarted/appfee (accessed 2026-12-16)
7. Steam Page Analyzer, Steam Direct fee explained (hakutulos, 30 % ei vahvistettu), https://www.steampageanalyzer.com/blog/steam-direct-fee-explained (accessed 2026-12-16)
8. PUBG Lookup, FAQ (hakutulos), https://pubglookup.com/faq (accessed 2026-12-16)
9. Stats Tracker for PUBG, App Store (hakutulos), https://apps.apple.com/app/id1397103813 (accessed 2026-12-16)
10. Overwolf, Apps for PUBG (hakutulos), https://www.overwolf.com/browse-by-game/pubg (accessed 2026-12-16)
11. Wikipedia, Overwolf (hakutulos, maksukertymä on yrityksen itse raportoima), https://en.wikipedia.org/wiki/Overwolf (accessed 2026-12-16)
12. PUBG developer docs, Telemetry (hakutulos), https://documentation.pubg.com/en/telemetry.html (accessed 2026-12-16)
13. PUBG developer docs, Matches endpoint (hakutulos), https://documentation.pubg.com/en/matches-endpoint.html (accessed 2026-12-16)
14. PUBG developer docs, Rate limits (hakutulos), https://documentation.pubg.com/en/rate-limits.html (accessed 2026-12-16)
15. PUBG developer FAQ (hakutulos), https://developer.pubg.com/faq (accessed 2026-12-16)
16. Overwolf support, What is Overwolf (osuus 20-30 %, hakutulos), https://support.overwolf.com/support/solutions/articles/9000176825-what-is-overwolf- (accessed 2026-12-16)
17. Overwolf developer docs, Subscriptions overview (Tebex, hakutulos), https://dev.overwolf.com/ow-native/monetization/subscriptions/overview (accessed 2026-12-16)
18. Overwolf payment process PDF (maksuehdot, hakutulos, ei avattu), https://dev.overwolf.com/assets/files/payment-process-non-israeli-partners-5e836e3bac5ae464f6c65fb48ecbefb6.pdf (accessed 2026-12-16)
19. Twitch developer docs, Bits in Extensions (hakutulos), https://dev.twitch.tv/docs/extensions/bits/ (accessed 2026-12-16)
20. TechCrunch, Bits in Extensions launch 2018 (hakutulos), https://techcrunch.com/2018/04/23/twitchs-creators-and-developers-gain-a-new-revenue-stream-with-launch-of-bits-in-extensions (accessed 2026-12-16)
21. Twitch developer homepage (64 %, hakutulos), https://dev.twitch.tv/ (accessed 2026-12-16)
22. Discord docs, App monetization (hakutulos), https://docs.discord.com/developers/platform/app-monetization (accessed 2026-12-16)
23. Discord support, Premium Apps (hakutulos), https://support-dev.discord.com/hc/es/articles/23810643331735-Premium-Apps-Required-Support-for-Monetizing-Apps (accessed 2026-12-16)
24. OBS forum, chat comment overlay thread (hakutulos), https://obsproject.com/forum/threads/any-tool-to-read-comments-on-youtube-etc-and-allow-moderator-to-choose-a-comment-to-highlight-as-text-overlay-on-live-video.119345 (accessed 2026-12-16)
25. StreamYard, Stream highlights generator (hakutulos), https://streamyard.com/blog/stream-highlights-generator (accessed 2026-12-16)
26. Power BI community, PUBG Power BI Tool (hakutulos, vanha), https://community.fabric.microsoft.com/t5/Data-Stories-Gallery/PUBG-Power-BI-Tool/m-p/444501 (accessed 2026-12-16)
27. Gosu.AI, sponsoroitu artikkeli (hakutulos, vanha, sponsoroitu), https://vip-develop.dotesports.com/?p=101940 (accessed 2026-12-16)
28. Tampereen yliopisto, Pelaajabarometri, STT-tiedote (hakutulos, Suomi, ei PC-työkalujen maksulukua), https://www.sttinfo.fi/tiedote/70753280/pelaajabarometri-seurapelaaminen-nousussa-mobiilipelaaminen-kaikkien-aikojen-ennatykseen (accessed 2026-12-16)
29. Sisäinen: 1f-vaihtoehdot.md (anti-cheat, Lemon Squeezy, 4,99 USD -laskelma), /home/user/taitomaatti/work/tuote-5k/1f-vaihtoehdot.md (accessed 2026-12-16)
30. Sisäinen: 1f-vaihtoehdot.check.md, /home/user/taitomaatti/work/tuote-5k/1f-vaihtoehdot.check.md (accessed 2026-12-16)
31. Sisäinen: 1d-kaytannot.md (itch.io ja Gumroad), /home/user/taitomaatti/work/tuote-5k/1d-kaytannot.md (accessed 2026-12-16)

## Gaps

- Suomenkielistä lähdettä ei löytynyt yhdellekään kysyntä-, kilpailija-, anti-cheat-, maksu- tai verokohdalle (no Finnish source found). Pelaajabarometri koskee pelaamista yleisesti, ei PC-työkalujen maksamista.
- Yksikään väite ei perustu avattuun sivuun. Kaikki ovat hakutulosten tekstejä.
- PUBG:n täydet käyttöehdot ja kaupallisen käytön sallittavuus eivät löytyneet. Tämä on pääesteen C2:lle.
- PUBG:n nykyinen kanta kolmannen osapuolen työkaluihin, BattlEye ja Easy Anti-Cheat eivät tarkistettu.
- Aim Trainer -sivujen sovellus-ID-yhteys ei varmistunut. Hinnat ja arvostelumäärät ovat hakutulosten tekstejä, eivätkä ne ole myyntilukuja.
- PUBG:n rekyylidata harjoitusmoodeissa ei löytynyt, joten C1:n aukko on osittainen.
- Steamin 30 % osuus on vain yhden blogin väite. Valven sopimusta ei nähty. Steamin hintojen ALV-sisältöisyys ei löytynyt.
- Discordin Premium Apps -palkkiot ovat Monetization Termsissä, jota ei avattu.
- Twitchin Bits-jako on 2018 julkaistu. Nykyinen jako ei vahvistunut, eikä Twitchin laajennuksen hyväksyntäehtoja tarkistettu.
- Overwolfin osuus: 20-30 % (Overwolfin tuki) ja "enemmistö kehittäjille" (toinen tuki) ovat ristiriidassa. Maksuehdot (60 pv, 200 USD) tulevat yhdestä PDF:stä, jonka kumppanipolku ei ole varmistettu.
- Gosu.AI:n, Mobalytics'in ja Tracker.gg:n nykyiset hinnat ja käyttäjämäärät eivät löytyneet. Mobalytics-haku ei tuottanut tuloksia.
- Reddit-ketjuja, joissa pelaajat pyytävät työkaluja, ei löytynyt. Medalin palautesivu on olemassa, mutta äänimäärät eivät näkyneet. Nexus Mods -lahjoituspisteet koskevat modeja muille peleille, ei PUBG:lle, eikä Thunderstore-tietoa löytynyt.
- Kukaan ehdokas ei saa kysyntäsignaalia, jolla olisi myyntilukua. Kaikki ostajalaskelmat ovat laskettuja, eivät mitattuja.
- Hintoihin ei ole tiedossa, sisältävätkö ne arvonlisäveron.
