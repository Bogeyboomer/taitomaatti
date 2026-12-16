# Pelaaja-assistentti: kilpailijat, kustannus, alustasäännöt ja kaksi porttia

Päivämäärä: 2026-12-16. Vaihe 2 (työntekijän kierros 2 kolmesta).

Merkinnät: (sivu avattu) = sivu avattiin ja luettiin tässä kierroksessa. (hakutulos) = tieto on hakutuloksen tekstistä, sivua ei avattu. (ei suomalaista lähdettä) = väite on kansainvälisestä lähteestä. Inference: = oma päätelmä, ei lähteen väite.

## Tiivistetty vastaus

- Gate A (maksava signaali): ei läpäisty vielä. Maksullisia tasoja löytyy (Streamlabs, Nexi, ai_licia), mutta yhtään käyttäjä-, myynti- tai arvostelumäärää maksullisille tuotteille ei löytynyt.
- Gate B (ilmainen työkalu tekee saman työn riittävän hyvin): ei läpäisty sellaisenaan. Ilmainen avoimen lähdekoodin projekti (Open-LLM-VTuber, MIT) tekee äänikeskustelun ja avatarin. Jäljelle jäävä aukko on striimaajille räätälöity osa (OBS-integraatio, coach-tila, viiveen hallinta), jota en pystynyt todentamaan.
- Kustannus: puheentunnistus, kielimalli ja puhesynteesi maksavat Inworld- ja ElevenLabs-hinnoilla noin 1 euroa tunnilta tai vähemmän, mutta kielimallin hintaa en tutkinut erikseen. Puheesta puheeseen -mallilla (OpenAI gpt-realtime) laskettu hinta on noin 2,5 dollaria tunnilta (Inference, oletuksilla, ks. kohta 6).
- Alustasäännöt: Twitchillä ei ole erillistä AI-ääni- tai avatar-sääntöä, Kickillä on AI-sisällön merkintävaatimus (maaliskuu 2026), YouTubessa tekoälyllä muokatun realistisen sisällön ilmoitusvelvollisuus. Suomessa ei ole erillistä lakia äänen suojaksi (ministeriön lausunto).
- Pelidata: Riot poistaa muistin lukemisen kolmannen osapuolen sovelluksilta oletuksena lokakuusta 2026. Virallinen rajapinta on se tie, jota kannattaa seurata.

## 1. Mitä ostaja saa ja mitä katsoja näkee

Inference: tuote olisi ohjelma (tai OBS-selaimen lähde), joka näyttää striimaajan webkamerakuvan viereen hahmon (mies tai nainen, valittava). Striimaaja puhuu mikrofoniin. Ohjelma tunnistaa puheen, lähettää sen kielimallille ja toistaa vastauksen äänenä. Hahmo animoituu puheen mukaan. Katsoja näkee hahmon ja kuulee sen puhuvan, jos striimaaja ei estä sitä. Coach-tilassa hahmo antaisi vinkkejä pelaajalle, mikä vaatii pelitietoa (kohta 8).

Sama konsepti on olemassa. Streamlabsin Intelligent Streaming Agent näyttää 3D-hahmon tai puhuu ilman hahmoa (Voice Only), ja se voi vaihtaa kohtauksia ja käsitellä tekniikkaa (hakutulos, https://streamlabs.com/intelligent-streaming-agent). Nvidia ja Inworld ovat mukana tuotteessa (hakutulos, https://blogs.nvidia.com/blog/rtx-ai-garage-logitech-streamlabs-agent).

## 2. Olemassa olevat tuotteet

Streamlabs Intelligent Streaming Agent (kutsutaan myös Sidekickiksi)
- Mitä tekee: AI-yhteistyökumppani chatissa, tuottaja (kohtausten vaihto, korostusten tallennus, toisto), tekninen tuki Streamlabs Desktopissa. Kehittyi Nvidian ja Inworldin kanssa (hakutulos, https://streamlabs.com/intelligent-streaming-agent ja https://gamesbeat.com/streamlabs-launches-the-intelligent-streaming-agent-an-ai-powered-co-host-and-producer/).
- Julkaisu: esiteltiin CES-messuilla, julkaisun ajankohta on lähteissä epäjohdonmukainen (hakutulos, https://www.pcgamer.com/software/ai/logitech-has-announced-an-intelligent-streaming-assistant-in-streamlabs-to-tell-you-when-your-live-stream-sucks). Onko se nyt saatavilla, en varmistanut.
- Hinta: vaatii Streamlabs AI:n. Ilmainen taso 100 vuorovaikutusta, Ultra 1 000 tai 5 000 kuukaudessa lähteestä riippuen (hakutulos, https://streamlabs.com/intelligent-streaming-agent). Lähteet ovat ristiriitaisia Ultra-tason rajasta.
- Ultra-tason hinta: 27 dollaria kuukaudessa tai 189 dollaria vuodessa (hakutulos, https://streamlabs.com/ultra). Yksi arvostelu mainitsee 19 dollaria kuukaudessa, mutta se on todennäköisesti vanhentunut (hakutulos, sama lähde).
- Suorituskyky: Streamlabsin oma testi, noin 3 prosenttia GPU:sta ydintoiminnoissa. Hahmo vie enemmän (hakutulos, https://streamlabs.com/intelligent-streaming-agent). Kyseessä on valmistajan väite.
- Käyttäjämäärä tai arvostelut: ei löytynyt. GamesRadar epäili hyötyä jo ennen laajaa julkaisua (hakutulos, https://www.gamesradar.com/hardware/peripherals/streamlabs-says-youll-be-able-to-change-the-look-of-its-ai-twitch-stream-co-host-but-my-heebies-are-still-jeebied).
- Peliyhteensopivuus: yksi Streamlabsin ohje mainitsee Fortnite-tuen (hakutulos, https://support.streamlabs.com/hc/en-us/articles/41120496794011-How-to-Set-Up-Streamlabs-Intelligent-Stream-Agent). Lista voi olla vanhentunut.

Nexi (AI Co-Host for Twitch and YouTube)
- Ilmainen taso ja maksulliset tasot alkaen 45 dollaria kuukaudessa, kolmannen osapuolen listauksen mukaan (hakutulos, https://ai.g2.com/marketplace/tools/nexi-ai-co-host-for-twitch-youtube-streamers ja https://www.theresanaiforthat.com/ai/nexi-ai-streamer). Virallista hintasivua ei avattu.

ai_licia
- Alkaen 6,42 dollaria kuukaudessa, kolmannen osapuolen listauksen mukaan. Tarjoaa Twitch- ja Discord-yhteisön vuorovaikutusta (hakutulos, https://www.producthunt.com/posts/ai_licia-1). Virallista hintaa ei varmistettu.

Cohost
- Alfa-vaiheessa, ilmainen toistaiseksi, maksulliset tasot tulevat myöhemmin. Jonotuslistalle ilmoittautuneet saavat alennuksen (hakutulos, https://cohost-website.pages.dev/). En tiedä, onko tämä sama kuin muut tuotteet.

AI Stream Companion (kudos.tv)
- Hinta ei näkynyt hakutuloksissa. Muutaman arvostelun mukaan yleisin valitus on "ei hinnan arvoinen", mutta näytteet ovat pieniä (hakutulos, https://topai.tools/t/ai-stream-companion).

Ei löytynyt: NVIDIA ACE -tuotetta striimaajille erillisenä, ei hintaa erikseen. Inworldin oma hintasivu on kohdassa 6.

## 3. Ilmaiset ja avoimen lähdekoodin vaihtoehdot

Open-LLM-VTuber
- Linkki: https://github.com/Open-LLM-VTuber/Open-LLM-VTuber (sivu avattu)
- Tähdet: sivu näytti 15,3 tuhatta (sivu avattu, sama sivu). Kolmannen osapuolen arvio 10 447 tähteä kertoo eri ajankohdan lukuja, joten en käytä sitä.
- Lisenssi: MIT. Mukana olevat Live2D-mallit ovat erillisen lisenssin alaisia (sivu avattu).
- Mitä tekee: äänikeskustelu Live2D-hahmolla, puheen keskeytys, kamera- ja näytönkaappaus näkyvyyteen, monta kielimalli-, puheentunnistus- ja puhesynteesivaihtoehtoa, offline-käyttö, työpöytätila (sivu avattu).
- Alustat: Windows, macOS, Linux. NVIDIA- ja muut GPU:t sekä CPU tuettuna, pilvipalvelut raskaisiin tehtäviin (sivu avattu).
- Vaikeus: asennusohjeet ovat Quick Start -dokumentaatiossa, jota en avannut. Inference: tavalliselle striimaajalle tämä on teknisesti vaativa (Python, mallit, mahdollisesti Docker, GPU). Viereen tuleva HTTPS-välityspalvelin on tarpeen, jos hahmoa käytetään etäyhteydellä, koska selain sallii mikrofonin vain suojatussa yhteydessä (sivu avattu).

AIRI
- Linkki: https://raw.githubusercontent.com/moeru-ai/airi/HEAD/README.md (hakutulos)
- Lisenssi MIT, TypeScript, avoin lähdekoodi (hakutulos, https://github.com/proj-airi/awesome-ai-vtubers). Tähtimäärää en varmistanut.

Amica
- Avoin käyttöliittymä 3D-hahmolle puheen kanssa (hakutulos, https://github.com/proj-airi/awesome-ai-vtubers). Tähtiä ja tarkempia tietoja en tarkistanut.

## 4. Gate A: maksava signaali

Löytyi:
- Streamlabs Ultra, 27 dollaria kuukaudessa (hakutulos, https://streamlabs.com/ultra). Tämä on Streamlabsin yleinen tilaus, ja agentti on yksi sen ominaisuuksista. Ei tiedetä, kuinka iso osa tilaajista käyttää agenttia.
- Nexi, alkaen 45 dollaria kuukaudessa, kolmannen osapuolen listauksen mukaan (hakutulos, https://ai.g2.com/marketplace/tools/nexi-ai-co-host-for-twitch-youtube-streamers).
- ai_licia, alkaen 6,42 dollaria kuukaudessa, kolmannen osapuolen listauksen mukaan (hakutulos, https://www.producthunt.com/posts/ai_licia-1).

Ei löytynyt:
- Käyttäjä- tai tilaajamääriä tuotteille, joissa on maksullinen taso.
- Myyntilukuja, rahoitustietoja tai julkisia tuloja.
- Suomalaista lähdettä striimaajien maksuhalukkuudesta tällaisiin työkaluihin (ei suomalaista lähdettä löydetty).

Verdict Gate A: ei läpäisty. Hinnoittelu on olemassa, mutta maksamisesta ei ole todisteita. Hinnat ovat kolmannen osapuolen listauksista, ja ne voivat olla vanhentuneita.

## 5. Gate B: ilmainen työkalu riittää?

Ilmainen työkalu tekee äänen ja hahmon (Open-LLM-VTuber, kohta 3). Ilmainen taso Streamlabsissa tekee yhteistyökumppania rajatulla määrällä vuorovaikutuksia (100) (hakutulos).

Jäljelle jäävä aukko (Inference, ei todennettu lähteistä):
- Striimin tuotantoon liittyvä integraatio (OBS-lähde, ääniliikenne, vain yhden ikkunan kuvan näyttäminen) ei näy Open-LLM-VTuberin dokumentissa, jonka sivun avasin. En tarkistanut OBS-tukea.
- Coach-tila vaatii pelitietoa, jota ilmainen työkalu ei tarjoa (kohta 8).
- Asennuksen vaikeus tavalliselle striimaajalle.
- Viive: en löytänyt mittauksia viiveestä kummallekaan puolelle.

Verdict Gate B: ei läpäisty sellaisenaan. Perus-keskustelu ja hahmo on jo ilmaisena saatavilla. Oma tuote tarvitsisi selvän lisäarvon striimaajien työnkulkuun, esimerkiksi helpon asennuksen, OBS-integraation ja coach-tilan pelidatalla.

## 6. Käyttökustannus tunnissa

Hinnat ovat hakutuloksista, sivuja ei avattu. Oletukset on merkitty.

Puheentunnistus (Deepgram Nova-3, suoratoisto):
- Deepgramin FAQ: noin 0,29 dollaria tunnilta pay-as-you-go-tasolla, monikielinen 0,35 (hakutulos, https://deepgram.com/pricing.md). Sivu on luettu vain hakutuloksena, sivu ei avautunut (ei avattu, DNS-virhe).
- Minuuttihinta 0,0077 dollaria, eli noin 0,46 dollaria tunnilta (hakutulos, https://deepgram.com/pricing.md). Lähteet ovat ristiriidassa keskenään, joten käytän molempia.

Kielimalli:
- Puheesta puheeseen -malli OpenAI gpt-realtime: audio 32 dollaria miljoonalta syötetokenilta, 64 dollaria miljoonalta tulostetokenilta. Syötteen audio 1 token/100 ms, tulosteen audio 1 token/50 ms (hakutulos, https://developers.openai.com/api/docs/models/gpt-realtime ja https://developers.openai.com/docs/guides/realtime-costs).
- Tekstipohjaisen kielimallin hintaa en tutkinut. Ei löytynyt tässä kierroksessa.

Puhesynteesi:
- Inworld TTS-2: listahinta 25 dollaria miljoonalta merkiltä, portaittain alennuksia (15 dollaria 300 dollarin kuukausitasolla, 12,50 dollaria 1 500 dollarin tasolla). Lähde: https://www.inworld.ai/tts ja https://docs.inworld.ai/tts/resources/billing (hakutulos). Lähteet ovat ristiriitaisia vanhempien mallien hinnoista.
- ElevenLabs Flash v2.5: 0,05 dollaria tuhannelta merkiltä (hakutulos, https://elevenlabs.io/pricing/api, kiinankielinen ja italiankielinen sivu). Englanninkielistä sivua en saanut auki.

Laskelma (Inference, oletukset):
- Oletus: striimi kestää 3 tuntia. Puhetta on 30 prosenttia ajasta (54 minuuttia), tahti 150 sanaa minuutissa, noin 6 merkkiä sanaa kohti. Tämä on 8 100 sanaa ja noin 48 600 merkkiä per striimi. Oletukset ovat omiani, eivät lähteen väitteitä.
- Puheesta puheeseen -malli: audio sisään 3 h × 3 600 s × 10 tokenia/s = 108 000 tokenia, kun audio menee jatkuvasti. Hinta 108 000 × 32 / 1 000 000 = 3,46 dollaria. Tuloste 54 min × 60 s × 20 tokenia/s = 64 800 tokenia, hinta 64 800 × 64 / 1 000 000 = 4,15 dollaria. Yhteensä noin 7,6 dollaria per 3 tunnin striimi, ja noin 152 dollaria 20 striimiltä kuukaudessa (60 tuntia).
- Erillinen ketju (STT + LLM + TTS): STT 0,87 tai 1,39 dollaria per 3 tuntia (0,29 tai 0,46 / h). TTS Inworldilla 1,22 dollaria (25 $/M × 48 600 merkkiä), tai ElevenLabsilla 2,43 dollaria (0,05 $/1000 × 48,6). Kielimalli on hinnoittelematon. Yhteensä ennen kielimallia: 2,09 - 2,61 dollaria per 3 tuntia (Inworld) tai 3,30 - 3,82 (ElevenLabs). 20 striimiä kuukaudessa: 41,70 - 52,02 dollaria (Inworld) tai 66,00 - 76,32 dollaria (ElevenLabs), ennen kielimallia.
- Muistutus: Streamlabsin Ultra maksaa 27 dollaria kuukaudessa ja sisältää tiettyjä rajoja. Puhesynteesi on yksi suurimmista kuluerästä, jos hahmo puhuu paljon.

Paikallinen malli omalla pelitietokoneella:
- Puheentunnistus: faster-whisper large-v3 vaatii noin 3,3 - 4,4 GB VRAM:ia FP16-tilassa ja 1,7 - 2,5 GB INT8-tilassa (hakutulos, https://www.runpod.io/articles/guides/best-gpu-for-whisper). Lähteiden välinen vaihtelu on suurta.
- Paikallinen kielimalli ja puhesynteesi: ei löytynyt tässä kierroksessa. Ei tietoa kulutuksesta.
- Pelin rinnalla ajaminen: ei mitattua tietoa. Streamlabsin 3 prosentin GPU-luku on valmistajan oma testi (hakutulos). Inference: jos peli käyttää GPU:ta täysin, tekoälyn lisäkuorma vie suorituskykyä ja voi nostaa viivettä. Tämä pitää mitata omalla koneella.

## 7. Alustasäännöt

Twitch
- Ei erillistä AI-äänen tai AI-hahmon merkintävaatimusta. Twitchin toimitusjohtaja Dan Clancy sanoi, ettei alustalla tarvita AI-ilmoitussääntöjä "toistaiseksi" (hakutulos, https://gamesbeat.com/twitch-ceo-dan-clancy-says-platform-doesnt-need-ai-disclosure-rules-for-now/).
- Bottien kehittäjä on vastuussa siitä, mitä botti kirjoittaa. Sääntö perustuu yleisiin Community Guidelines -ehtoihin ja kehittäjäsopimukseen (hakutulos, https://discuss.dev.twitch.tv/t/twitchs-policy-on-third-party-chat-bots/28195, ja https://dev.twitch.tv/docs/extensions/guidelines-and-policies). Foorumin vastaus Twitchin henkilöstöltä, ei virallinen ohje.
- Deepfake-seksisisältö on kielletty, ja tunnistettavan henkilön syvävääri-intiimikuvat ovat kiellettyjä (hakutulos, Twitch-ohjeiden yhteenvetoja: https://techcrunch.com/2023/12/15/twitch-rolls-back-artistic-nudity-sexual-content-policy-ai-nudes ja https://www.pcgamer.com/twitch-starts-to-address-deepfake-porn-and-the-first-thing-to-go-is-that-phrase). Twitchin oma sivu (https://safety.twitch.tv/articles/en_US/Knowledge/Community-Guidelines) ei avautunut.
- Tekoälykoulutus: mediaraporttien mukaan Twitch-lähetykset ovat oletusarvoisesti mukana Amazonin AI-koulutuksessa, ellei striimaaja kytke asetusta pois. Lähteet ovat ristiriitaisia ja yksi on tekoälyn kirjoittama. Vahvista Twitchin omalta sivulta (https://www.pcgamer.com/software/ai/twitch-under-fire-for-new-gen-ai-training-system-for-amazon-says-its-on-by-default-because-if-it-was-opt-in-nobody-would-opt-in/, hakutulos).

YouTube
- Realistisesti muokattu tai synteettinen sisältö on ilmoitettava. Oman äänen kloonaus voiceover-käyttöön on listattu vähäisten muutosten joukkoon, ei ilmoitusvelvollinen. Toisen henkilön äänen kloonaus vaatii ilmoituksen (hakutulos, https://support.google.com/youtube/answer/14328491). Ohjeen tiedot ovat vuodelta 2023-2024 eikä ole varmistettu nykyversiota.
- Live-striimiin liittyvää sääntöä YouTubessa en löytänyt.

Kick
- Maaliskuussa 2026 päivitetyt yhteisöohjeet (19.3.2026) vaativat realistisen tekoälysisällön merkitsemistä otsikossa tai näytöllä (hakutulos, https://streamscharts.com/news/kick-updates-community-guidelines ja https://help.kick.com/ja/articles/15063647). Lähteet ovat kolmansien osapuolten, joten tarkista kick.com:n omat ohjeet.

TikTok (vertailu, ei Gate-kohteena)
- Hakutulos antaa TikTok Live -säännön "ei reaaliaikaista AI-puhetta" (hakutulos, https://www.socialmediatoday.com/news/tiktok-bans-ai-generated-voices-in-shopping-livestreams/822977/). Tämä on hakutuloksen tiivistelmä, en avannut TikTokin sivua. Tämä on tärkeä, jos tuote halutaan myös TikTok Liveen.

Bottimerkintä: en löytänyt sääntöä, joka vaatisi bottien ilmoittamista katsojille Twitchissä tai YouTubessa.

## 8. Coach-tila: pelidata ja anti-cheat

Virallinen tie: pelin oma rajapinta.
- Steam: Steamworks-dokumentaation ISteamUserStats-rajapinta, jolla luetaan käyttäjän pelitilastoja ja saavutuksia. Vaatii Web API -avaimen ja Steam ID:n (hakutulos, https://partner.steamgames.com/doc/webapi/ISteamUserStats). Tämä ei anna reaaliaikaista ottelutilaa, joten coach-tila ei toimi Steamin tilastoilla livenä. Inference.
- Muut pelit: en tutkinut erikseen (esimerkiksi Riotin tai muiden pelien rajapinnat). Ei löytynyt tässä kierroksessa.

Muistin lukeminen:
- Riot Games aloittaa 6.10.2026 muistin lukemisen estämisen oletuksena kaikilta tuntemattomilta kolmannen osapuolen sovelluksilta kaikissa nimikkeissään. Hyväksytyille työkaluille on siirtymäaika huhtikuuhun 2027 asti, minkä jälkeen niiden on käytettävä virallisia rajapintoja (hakutulos, https://support.riotgames.com/en-us/riot/performance/game-memory-access-removed-for-third-party-apps).
- Inference: muistin lukeminen on korkean riskin tapa, eikä sitä kannata rakentaa.

Ruudun lukeminen (kuvankaappaus ja tunnistus):
- Yksi overlay-EULA varoittaa, että anti-cheat-suojatuissa peleissä käytetään omalla vastuulla, ja että anti-cheat-sääntöjä voidaan muuttaa ilmoittamatta. Tämä on yhden toimittajan sopimus (hakutulos, https://store.steampowered.com//eula/4747010_eula_1). Ei yleistä pätevyyttä.
- Ruudun tunnistus ja muistin tunnistus ovat eri tarkastuksia tutkimuksen mukaan. Tämä on hakutulos, ei virallinen ohje (hakutulos, https://game-research.github.io/presentations/2025-08-10-defcon33-playing-dirty-without-cheating.pdf).
- Inference: ruudunlukeminen on pienempi riski kuin muistin lukeminen, mutta pelien ehdot ovat usein laajoja. Jokaisen pelin ehdot pitää lukea erikseen. En lukenut yhtään pelin ehtoja.

## 9. Toteutus, testaus ja omistajan testit

Toteutustapa (Inference): OBS-selaimen lähde tai erillinen ohjelma, joka toistaa hahmon ja puhuu. Palvelu tarvitaan, jos kielimalli on pilvessä. Dokumentaatiota OBS-lähteistä en tarkistanut.

Linux: agentti voi rakentaa ja testata ilman näytönohjainta esimerkiksi STT- ja TTS-pilvirajapinnoilla ja testidatalla. Open-LLM-VTuber tukee Linuxia (sivu avattu). Inference: hahmon animaation ja GPU-viiveen testaus vaatii oikean laitteiston.

Omistajan testit Windows-striimikoneella (Inference):
- OBS-integraatio ja hahmon näyttö ilman kaatumisia.
- Mikrofonin ja kaiuttimen kaiku, jos hahmon ääni menee mikrofoniin.
- Viive puheen loppumisesta hahmon vastaukseen, mitattuna sekunteina.
- Kuormitus pelin aikana (GPU, CPU, FPS).
- Pelien ehdot ja anti-cheat ennen kuin mitään ruutua luetaan.

## 10. Riskit

- Laatu ja viive: huono tai hidas yhteistyökumppani on pahempi kuin hiljaisuus. Ei löytynyt mittauksia tai käyttäjäkokemuksia (lukuun ottamatta GamesRadarin epäilyä). Tätä ei todennettu.
- Sisällön valvonta: hahmo voi sanoa loukkaavia asioita striimissä. Ei löytynyt tutkimusta tai alustan vastuu-ohjeita koskien pelaajan assistenttia. Twitchin FAQ sanoo, että striimaaja vastaa omasta sisällöstään. Sivun URL ei ole varmistettu, tieto tulee hakutuloksen tiivistelmästä (hakutulos, https://techcrunch.com/2023/12/15/twitch-rolls-back-artistic-nudity-sexual-content-policy-ai-nudes ei ole tämä lähde, käytä Twitchin omaa FAQ-sivua).
- Äänen ja kasvojen jäljittely: Suomessa ei ole erillistä lakia, joka suojaisi henkilön ääntä, ulkonäköä tai liikettä tekoälyltä. Asiaa säätelevät yleiset oikeudet (henkilörekisteri, tekijänoikeus, persoonallisuusoikeus). Lähde: opetus- ja kulttuuriministeriön tiedote (hakutulos, https://valtioneuvosto.fi/-/1410845/okm-on-kaynnistanyt-selvityksen-syvavaarennosten-vaikutuksista-luoviin-aloihin). Turun yliopiston opinnäyte kuvaa tilannetta (hakutulos, https://www.utupub.fi/items/041fde4d-1fc9-40bc-a8da-60a8c573d953/full). Oma äänen kloonaus on eri tilanne kuin toisen henkilön ääni. EU:n AI-säädöksen läpinäkyvyysvelvoitteita en varmistanut (ei suomalaista lähdettä).
- Kustannus, jos käyttäjiä on paljon: kohdan 6 laskelma näyttää, että yhden striimaajan 60 tunnin kuukausi maksaa 40-150 dollaria API-hinnoilla. Tätä kertyy skaalautuessa suoraan. Inference.

## Kokonaiskuva

Tuotteen idea on olemassa. Kilpailijoita on: Streamlabs (maksullinen ja ilmainen taso), Nexi ja ai_licia (kolmannen osapuolen hinnat), ilmainen Open-LLM-VTuber (15,3 tuhatta tähteä). Maksamisesta ei ole näyttöä. Ennen rakentamista kannattaa tarkistaa Streamlabsin ja Nexin hinnat ja käyttäjämäärät, sekä tehdä kokeilu, jolla mitataan, käyttävätkö striimaajat tällaista hahmoa oikeasti. Lisäksi kielimallin hinta ja viive pitää mitata.

## Aukot

- Streamlabs-hintasivu ei avautunut (DNS-virhe). Hinnat ovat hakutuloksista.
- Deepgramin hintasivu ei avautunut (DNS-virhe). Hinnat ovat ristiriitaisia.
- Twitchin ja Kickin omat ohjesivut eivät avautuneet (Twitch: DNS-virhe). Kick-tiedot ovat kolmansien lähteiden.
- Tekstipohjaisen kielimallin hintaa ei tutkittu.
- Coach-tilan muiden pelien rajapintoja (Riot, muut) ei tutkittu.
- OBS-lähteen tekninen toteutus ei varmistettu.
- Viive (puhe-vastaus) ei mitattu kummallakaan puolella.
- Ei löytynyt tutkimusta tai arvostelua, jossa striimaajat käyttäisivät hahmoa oikeasti.
- Suomalaisia lähteitä striimaajien maksuhalukkuudesta, Suomen striimaajamarkkinasta tai suomenkielisistä AI-striimityökaluista ei löytynyt. Streamhub.worldin suomenkieliset blogit ovat markkinointisisältöä eikä niitä käytetty todisteena.
- Puhelu- ja pelaajien määrät striimialustoilla, Suomen markkinasta: ei löytynyt.
- Lakiasiat (EU AI Act, Suomen henkilörekisteri, persoonallisuusoikeus) vaativat lakimiehen arvion.
- Pelaajien ja katsojien toimintatavat (esimerkiksi hahmon vaikutus katsojamäärään) eivät ole todennettuja.

## Sources
1. Streamlabs Intelligent Streaming Agent https://streamlabs.com/intelligent-streaming-agent (accessed 2026-12-16, hakutulos)
2. NVIDIA blog, Streamlabs Streaming Assistant https://blogs.nvidia.com/blog/rtx-ai-garage-logitech-streamlabs-agent (accessed 2026-12-16, hakutulos)
3. GamesBeat, Streamlabs Intelligent Streaming Agent https://gamesbeat.com/streamlabs-launches-the-intelligent-streaming-agent-an-ai-powered-co-host-and-producer/ (accessed 2026-12-16, hakutulos)
4. PC Gamer, Logitech Streamlabs assistant https://www.pcgamer.com/software/ai/logitech-has-announced-an-intelligent-streaming-assistant-in-streamlabs-to-tell-you-when-your-live-stream-sucks (accessed 2026-12-16, hakutulos)
5. GamesRadar, Streamlabs co-host critique https://www.gamesradar.com/hardware/peripherals/streamlabs-says-youll-be-able-to-change-the-look-of-its-ai-twitch-stream-co-host-but-my-heebies-are-still-jeebied (accessed 2026-12-16, hakutulos)
6. Streamlabs setup guide https://support.streamlabs.com/hc/en-us/articles/41120496794011-How-to-Set-Up-Streamlabs-Intelligent-Stream-Agent (accessed 2026-12-16, hakutulos)
7. Streamlabs Ultra pricing https://streamlabs.com/ultra (accessed 2026-12-16, hakutulos)
8. Nexi, G2 listing https://ai.g2.com/marketplace/tools/nexi-ai-co-host-for-twitch-youtube-streamers (accessed 2026-12-16, hakutulos)
9. Nexi, There's an AI for That https://www.theresanaiforthat.com/ai/nexi-ai-streamer (accessed 2026-12-16, hakutulos)
10. ai_licia, Product Hunt https://www.producthunt.com/posts/ai_licia-1 (accessed 2026-12-16, hakutulos)
11. Cohost https://cohost-website.pages.dev/ (accessed 2026-12-16, hakutulos)
12. AI Stream Companion, TopAI https://topai.tools/t/ai-stream-companion (accessed 2026-12-16, hakutulos)
13. Open-LLM-VTuber GitHub https://github.com/Open-LLM-VTuber/Open-LLM-VTuber (accessed 2026-12-16, sivu avattu)
14. AIRI README https://raw.githubusercontent.com/moeru-ai/airi/HEAD/README.md (accessed 2026-12-16, hakutulos)
15. Awesome AI VTubers list https://github.com/proj-airi/awesome-ai-vtubers (accessed 2026-12-16, hakutulos)
16. OpenAI gpt-realtime model page https://developers.openai.com/api/docs/models/gpt-realtime (accessed 2026-12-16, hakutulos)
17. OpenAI realtime costs https://developers.openai.com/docs/guides/realtime-costs (accessed 2026-12-16, hakutulos)
18. ElevenLabs API pricing https://elevenlabs.io/pricing/api (accessed 2026-12-16, hakutulos)
19. Deepgram pricing https://deepgram.com/pricing.md (accessed 2026-12-16, hakutulos)
20. Inworld TTS billing https://docs.inworld.ai/tts/resources/billing (accessed 2026-12-16, hakutulos)
21. Inworld TTS page https://www.inworld.ai/tts (accessed 2026-12-16, hakutulos)
22. faster-whisper VRAM guide, RunPod https://www.runpod.io/articles/guides/best-gpu-for-whisper (accessed 2026-12-16, hakutulos)
23. Riot Games, game memory access removed for third-party apps https://support.riotgames.com/en-us/riot/performance/game-memory-access-removed-for-third-party-apps (accessed 2026-12-16, hakutulos)
24. Steamworks ISteamUserStats https://partner.steamgames.com/doc/webapi/ISteamUserStats (accessed 2026-12-16, hakutulos)
25. Steam EULA, overlay vendor https://store.steampowered.com//eula/4747010_eula_1 (accessed 2026-12-16, hakutulos)
26. DEF CON 33 presentation on anti-cheat detection https://game-research.github.io/presentations/2025-08-10-defcon33-playing-dirty-without-cheating.pdf (accessed 2026-12-16, hakutulos)
27. Kick community guidelines update, Streams Charts https://streamscharts.com/news/kick-updates-community-guidelines (accessed 2026-12-16, hakutulos)
28. Kick help article https://help.kick.com/ja/articles/15063647 (accessed 2026-12-16, hakutulos)
29. GamesBeat, Twitch CEO on AI disclosure https://gamesbeat.com/twitch-ceo-dan-clancy-says-platform-doesnt-need-ai-disclosure-rules-for-now/ (accessed 2026-12-16, hakutulos)
30. Twitch developer forum, third-party chat bots https://discuss.dev.twitch.tv/t/twitchs-policy-on-third-party-chat-bots/28195 (accessed 2026-12-16, hakutulos)
31. Twitch developer guidelines https://dev.twitch.tv/docs/extensions/guidelines-and-policies (accessed 2026-12-16, hakutulos)
32. TechCrunch, Twitch rolls back AI nudity policy https://techcrunch.com/2023/12/15/twitch-rolls-back-artistic-nudity-sexual-content-policy-ai-nudes (accessed 2026-12-16, hakutulos)
33. PC Gamer, Twitch deepfake porn policy https://www.pcgamer.com/twitch-starts-to-address-deepfake-porn-and-the-first-thing-to-go-is-that-phrase (accessed 2026-12-16, hakutulos)
34. PC Gamer, Twitch AI training default https://www.pcgamer.com/software/ai/twitch-under-fire-for-new-gen-ai-training-system-that-harvests-streamer-data-for-amazon-says-its-on-by-default-because-if-it-was-opt-in-nobody-would-opt-in/ (accessed 2026-12-16, hakutulos)
35. YouTube Help, disclosing altered or synthetic content https://support.google.com/youtube/answer/14328491 (accessed 2026-12-16, hakutulos)
36. Social Media Today, TikTok AI voices in livestreams https://www.socialmediatoday.com/news/tiktok-bans-ai-generated-voices-in-shopping-livestreams/822977/ (accessed 2026-12-16, hakutulos)
37. Valtioneuvosto, OKM selvitys syvavaarennoksista https://valtioneuvosto.fi/-/1410845/okm-on-kaynnistanyt-selvityksen-syvavaarennosten-vaikutuksista-luoviin-aloihin (accessed 2026-12-16, hakutulos)
38. Turun yliopisto, The Unauthorised Commercial Use of Person's Voice in AI https://www.utupub.fi/items/041fde4d-1fc9-40bc-a8da-60a8c573d953/full (accessed 2026-12-16, hakutulos)

## Gaps
- Streamlabs.com, safety.twitch.tv ja deepgram.com eivät ratkea DNS:ssä, joten näiden sivujen tiedot ovat hakutuloksista.
- Tekstipohjaisen kielimallin hinta, paikallisen kielimallin ja puhesynteesin vaatimukset: ei löytynyt.
- Coach-tilan muiden pelien rajapinnat ja niiden ehdot: ei tutkittu.
- Käyttäjä-, tilaaja- ja myyntiluvut kaikille tuotteille: ei löytynyt.
- Suomalaiset lähteet striimaajien maksuhalukkuudesta ja markkinasta: ei löytynyt.
- Viive, laatu ja sisällönvalvonta käytännössä: ei mitattu.
- EU:n AI-säädöksen ja Suomen lain tulkinta äänen käytöstä: vaatii lakimiehen arvion.
- Ilmaisten hahmotyökalujen OBS-integraatio: ei todennettu.
