# Tuote-5k, vaihe 1b: kuusi itsepalvelutuotetta

Päivä: 2026-12-15. Tavoite: 5 000 € / kk liikevaihto ilman ALV:a, 2027-06-15 mennessä.
Tehty: kierros 1: 14 verkkohakua (budjetti 15). Kierros 2 (korjaukset): 4 verkkohakua (budjetti 6). Tämän tiedoston lähteistä yhtään sivua ei ole avattu itse, ellei lähteessä toisin mainita. Hinnat ja ehdot perustuvat hakutulosten tiivistelmiin, joten ne on tarkistettava alkuperäiseltä sivulta ennen päätöstä.

## Lyhyt vastaus

Kuudesta vaihtoehdosta pienin asiakasmäärä on vaihtoehdossa 5 (suomenkielinen somevideokurssi, 34 kauppaa kuukaudessa). Suurin on vaihtoehdossa 4 (suomenkielinen AI-uutiskirje, 698 tilaajaa). Kaikille yhteinen riski on, että asiakkaita ei saada ilman maksettua mainontaa eikä KYROBOTilla ole vielä omaa yleisöä (Inference: perustuu siihen, ettei tehtävässä ole rahaa mainontaan eikä lähteistä löytynyt todennettua kasvuaikataulua).

Kahden rajan tulos:
- Kontaktiton tuki: kyllä kohdissa 3 ja 6 (ehdollisesti, ks. kohdat). Muissa tuki vaatii agentin luonnoksen ja omistajan hyväksynnän, eli se ei ole kontaktitonta.
- 0 € ennen myyntiä: ei yhdessäkään kohdassa. Jokaisessa on vähintään yksi kulu ennen ensimmäistä myyntiä tai kulu, jonka nollaksi ei ole voitu osoittaa (ks. Kulut-rivit). Ehto voi täyttyä kohdissa 3 ja 6, jos myynti tehdään Payhipin ilmaisella tasolla ja sisältö tehdään ilman maksullisia työkaluja (Inference, ei varmennettu).

## Laskentakaava ja yhteiset oletukset

- Asiakkaat tai kaupat kuukaudessa = 5 000 € / hinta ilman ALV. Kertamaksuissa tämä tarkoittaa kauppoja kuukaudessa, tilauksissa aktiivisia tilaajia.
- Suomalaiselle kuluttajalle hinta ilman ALV = hinta ALV:n kanssa / 1,255, koska Suomen sovellettava ALV-kanta on 25,5 % (Verohallinto: https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/ , hakutulos, sivu ei avattu). Kun myyntiä tehdään muihin EU-maihin, sovelletaan ostajan maan ALV-kantaa ja OSS-ilmoitusta (sama lähde). Tämä on tarkistettava kirjanpitäjältä.
- Maksupalkkiot vähentävät tuloa, mutta liikevaihto lasketaan tässä brutto ilman ALV:a. Palkkiot näkyvät kohdissa, joissa lähde niistä löytyi.
- Dollarimääräisiä vertailuhintoja ei ole muutettu euroiksi, koska valuuttakurssia ei ole varmennettu. Oman tuotteen hinnat on asetettu euroina.
- Tukiviestien määrä on Inference: oletus on yksi tukiviesti 20 tilaajaa kohden kuukaudessa (tilaustuotteet) ja yksi 50 kauppaa kohden kuukaudessa (kertamaksutuotteet). Oletusta ei ole mitattu tai lähteistetty.

## Markkinatieto (Suomi)

- 41 % 16–89-vuotiaista suomalaisista käytti generatiivisia tekoälypalveluja viimeisen kolmen kuukauden aikana vuonna 2025. Nuorista 16–24-vuotiaista 67 %. Lähde: Tilastokeskus, https://stat.fi/julkaisu/cmh32zpp67l1z07w6yfukiiqd (hakutulos, sivua ei avattu).
- 76 % väestöstä käytti sosiaalisen median palveluja viimeisen kolmen kuukauden aikana, ja 74 % katsoi videoita internetin videopalveluissa (YouTube, TikTok tms.). Lähde: Tilastokeskus, julkaisu "Väestön tieto- ja viestintätekniikan käyttö 2026", https://stat.fi/fi/julkaisu/cmfpf8mo31jmt08vxvb2rpui1 (hakutulos, sivua ei avattu). Tilastovuosi, jolle 76 % ja 74 % pätevät, ei varmistunut tekstistä (unverified).
- 94 % 16–89-vuotiaista oli käyttänyt internetiä vuonna 2025. Lähde: Tilastokeskus, julkaisu "Väestön tieto- ja viestintätekniikan käyttö 2025", https://stat.fi/fi/julkaisu/cm17ljoxe8rp907w135dayxbu (hakutulos, sivua ei avattu).
- Suomenkielisten määrää ei ole löydetty lähteistä. Tilastokeskuksen kansalaisuustaulu ei kerro kielestä (unverified).

---

## 1. Suomenkielinen AI-äänikumppani (kuluttajatilaus)

- Mitä: Sovellus tai verkkopalvelu, jossa käyttäjä puhuu tekoälylle suomeksi ja kuuntelee vastauksia. Kuukausitilaus.
- Ostaja ja ongelma: Suomenkielinen käyttäjä, joka haluaa keskustella ääneen tekoälyn kanssa suomeksi. Ongelma: englanniksi tehdyt kumppanit eivät välttämättä toimi suomeksi hyvin (unverified, ei lähdettä; Inference).
- Kieli ja markkina: Suomi (suomenkielinen).
- Hinta ja malli: 9,90 € / kk sis. ALV, eli 7,89 € / kk ilman ALV. Hinta on oma oletus, ei Suomen markkinahinta (no Finnish source found).
  - Vertailu: Character.ai c.ai+ on 9,99 $/kk tai 94,99 $/v (https://www.eesel.ai/en/blog/character-ai-pricing, kolmannen osapuolen sivu, hakutulos). Dollarimäärää ei ole muutettu euroiksi.
  - Vertailu: Replika Pro on noin 19,99 $/kk (https://www.eesel.ai/blog/replika-ai-pricing, kolmannen osapuolen sivu, hakutulos; Replika ei julkaise hintaa selkeästi verkossa). Dollarimäärää ei ole muutettu euroiksi.
- Laskelma: 5 000 € / 7,89 € = 633,7, pyöristetään ylös 634 tilaajaan. Tarkistus: 634 × 7,89 € = 5 002,26 € / kk ilman ALV. (Kierros 1 antoi väärin 5 001,26 €. Korjattu kierroksella 2.)
- Asiakkaat ilman yhteydenottoa: Lyhyet suomenkieliset äänidemot omissa TikTok-, Instagram- ja YouTube Shorts -kanavissa, ilmainen kokeilu sovelluksessa, Google-haku suomeksi. Miksi voi toimia: 41 % suomalaisista on käyttänyt generatiivista tekoälyä ja 74 % katsoo videoita (Tilastokeskus, yllä). Inference: suomenkielisen äänitekoälyn haun määrää ei ole mitattu, joten kanavan toimivuus on oletus.
- Asiakastuki ilman kontaktia: hyväksynnöin. Ei vastauskanavaa, ei agentin vapaata vastaamista. Agentti luonnostelee vastaukset tukiviesteihin, ja omistaja hyväksyy jokaisen ennen lähettämistä. Arvio: noin 7 hyväksyntää / vko, kun tilaajia on 634 (Inference: 634 / 20 = 31,7 viestiä / kk, eli noin 7,3 / vko; oletus 20 tilaajaa / viesti / kk, ei lähdettä).
- Kulut: (a) Myynnistä vähennettävät: maksunvälitys tai merchant of record, esimerkiksi Paddle 5 % + 0,50 USD / checkout-tapahtuma (https://www.paddle.com/pricing, hakutulos, sivu ei avautunut; ks. 1b-kaytannot.md). Tilaustapahtumien hinnoittelu ei ole varmennettu (unverified). (b) Ennen myyntiä tai kuukausittain: puhe- ja kielimallin API-käyttö, jonka hinta ei ole varmennettu (unverified). Hosting, joka ylittää ilmaisen tason (ei varmennettu). Vercelin Hobby-taso ei ole kaupalliseen käyttöön (hakutulos, ks. 1b-kaytannot.md). Jos sovellus jaetaan Applen App Storessa, Apple Developer Program maksaa 99 USD / vuosi (https://developer.apple.com/programs/enroll/, avattu checkerin toimesta, ks. 1b-kaytannot.check.md). Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä.
- Kilpailijat:
  - Replika (englanti) ja Character.ai (englanti), hinnat yllä.
  - ChatGPT Plus 23 €/kk EU-alueella (https://tech-insider.org/fi/meta-ai-vs-chatgpt-vs-gemini-vs-claude-tekoalyavustajat-2026/, suomenkielinen vertailusivu, lähde on heikko, hakutulos).
  - Suomenkielistä AI-äänikumppania ei löytynyt (no Finnish source found).
- Agentit viikoittain: Tuotetaan 3–5 someviestiä ja yksi demovideo, ylläpidetään ohjeistusta ja kielimallin asetuksia. Hyväksyttäviä ulkoisia toimia, tukiviestit mukaan lukien: noin 4–8 / vko (Inference). Tukiviestit on kuvattu erikseen yllä.
- Rakennusaika ensimmäiseen myytävään versioon: 3–6 kk (Inference). Kuuden kuukauden aikataulussa tämä on tiukka.
- Pääriski: Suomenkielisen äänen laatu ja puhekäyttöliittymän virheet. Lisäksi companion-sovellusten sääntely: Replika sai lähteen otsikon mukaan 5 M € sakon (https://scribehow.com/o/3p-8bZkwTZO7rqtQR1HGSw/page/Replika_Review_2026_The_AI_Companion_That_Got_Fined_euro5M__Is_It_Still_Worth_Using__siVxaR7TShSgBhaRaZ6osg, toissijainen lähde, hakutulos, alkuperäistä päätöstä ei avattu, unverified; no Finnish source found). Tietosuoja ja EU AI Act vaativat erillisen tarkistuksen.

---

## 2. Englanninkielinen AI-sanelusovellus ammattilaisille (globaali, kuukausitilaus)

- Mitä: Puhe-tekstimuunnos ja sanelu kaikkiin sovelluksiin tietokoneella. Kuukausi- tai vuositilaus.
- Ostaja ja ongelma: Ammattilaiset ja tekijät, jotka kirjoittavat paljon (sähköposti, raportit, sisällöt). Ongelma: kirjoittaminen on hidasta.
- Kieli ja markkina: Englanti, globaali.
- Hinta ja malli: 12,00 € / kk ilman ALV (oma oletus; no Finnish source found). Vertailu, kaikki dollarimääräisiä ja kolmannen osapuolen tai hakutulosten tiivistelmiä (no Finnish source found): Wispr Flow Pro 15 $/kk tai 12 $/kk vuositilauksena (https://wisprflow.ai/pricing, sivu ei avattu kokonaan, hakutulos). Willow alkaa 15 $/kk (https://willowvoice.com/blog/wispr-flow-worth-it-review, hakutulos). Superwhisper 8,49 $/kk tai 84,99 $/v (https://superwhisper.com/vs/wispr-flow/pricing, hakutulos).
- Laskelma: 5 000 € / 12,00 € = 416,7, pyöristetään 417 tilaajaan. Tarkistus: 417 × 12,00 € = 5 004,00 € / kk ilman ALV.
- Asiakkaat ilman yhteydenottoa: LinkedIn- ja TikTok-demot englanniksi, hakusanat englanniksi. Inference: haku on kilpailtu, ja kanava vaatii kokeneen hakusanatyön.
- Asiakastuki ilman kontaktia: hyväksynnöin. Agentti luonnostelee vastaukset, omistaja hyväksyy jokaisen. Arvio: noin 5 hyväksyntää / vko, kun tilaajia on 417 (Inference: 417 / 20 = 20,9 / kk, eli noin 4,8 / vko; sama oletus kuin kohdassa 1).
- Kulut: (a) Myynnistä vähennettävät: sovelluskauppojen palvelumaksut tälle tuotteelle eivät ole varmennettuja (unverified). Paddle 5 % + 0,50 USD / checkout-tapahtuma (https://www.paddle.com/pricing, hakutulos, sivu ei avautunut). (b) Ennen myyntiä tai kuukausittain: puhe-API:n käyttö, hinta ei varmennettu (unverified). Apple Developer Program 99 USD / vuosi, jos sovellus jaetaan macOS- tai iOS-alustalla (https://developer.apple.com/programs/enroll/, avattu checkerin toimesta). Inference: macOS-sovelluksen jakelu vaatii tämän tilin. Google Play 25 USD kertamaksu, jos sovellus jaetaan Androidille (https://support.google.com/googleplay/android-developer/answer/112622, hakutulos). Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä.
- Kilpailijat: Wispr Flow (ilmainen taso 2 000 sanaa viikossa Macissa ja Windowsissa, https://willowvoice.com/blog/wispr-flow-worth-it-review, hakutulos), Willow, Superwhisper (linkit yllä). Suomen kielen tuki: Soniox mainostaa suomenkielistä sanelua ja väittää parempaa tarkkuutta kuin muut, mutta tämä on toimittajan oma väite (https://soniox.com/soniox-app/for/consultants-dictate-deliverables-in-finnish, ei riippumaton vertailu, hakutulos).
- Agentit viikoittain: Sovelluksen päivitykset ja julkaisut. Hyväksyttäviä ulkoisia toimia: noin 3–6 / vko (Inference). Tukiviestit on kuvattu erikseen yllä.
- Rakennusaika: 4–9 kk, koska sovellus vaatii käyttöjärjestelmäkohtaisen työn (Inference).
- Pääriski: Isot toimijat ovat jo markkinassa ja ilmainen taso tekee hinnasta vaikean. Rakennusaika ylittää todennäköisesti 2027-06-15:n. Lisäksi Suomen kielen laatu on vain toimittajan väite.

---

## 3. Suomenkieliset somepohjat (kertamaksu)

- Mitä: Valmiit suomenkieliset sisältö- ja kuvapohjat (esim. Canva-pohjat tai vastaavat) somepostauksiin, sisältöön ja Reels-kansiin. Ostaa kerran.
- Ostaja ja ongelma: Yrittäjät ja somemarkkinoijat, jotka tekevät sisällön itse ja haluavat säästää aikaa.
- Kieli ja markkina: Suomi (suomenkielinen sisältö), mutta pohjat voivat toimia kaikille.
- Hinta ja malli: 19,00 € sis. ALV, eli 15,14 € ilman ALV (oma oletus; no Finnish source found). Vertailu: myyjän 30 pohjan someryhmä Payhipissä 9,99 $ (https://payhip.com/b/oBnpD, kolmannen osapuolen myyjä, hakutulos; no Finnish source found). Yksittäinen Canva-pohja 5–15 $ ja brändipaketit 37–97 $ (https://payhip.com/blog/how-to-sell-canva-templates/, hakutulos, tiivistelmä, unverified tarkemmin; no Finnish source found).
- Laskelma: 5 000 € / 15,14 € = 330,2, pyöristetään 331 kauppaan kuukaudessa. Tarkistus: 331 × 15,14 € = 5 011,34 € / kk ilman ALV.
- Lisenssi (Canvan ehdot): Pro-sisältöä sisältävät pohjat voi myydä vain Canva-mallilinkkeinä, ei PDF-tiedostoina tai muina tiedostoina. Pelkällä ilmaisella sisällöllä tehdyt pohjat voi myydä PDF-tiedostoina tai mallilinkkeinä (https://canva.com/help/using-canva-to-create-products-for-sale/, hakutulos). Inference: latauksena Payhipissä myytävät pohjat onnistuvat vain ilmaisella sisällöllä. Tämä rajoittaa tuotteen sisältöä. Canva-lisenssin rajoitus on siis vahvistettu hakutuloksen tasolla, mutta alkuperäistä sivua ei ole avattu.
- Asiakkaat ilman yhteydenottoa: Omat somekanavat, joissa näytetään pohjia käytössä. Inference: suomenkielinen pieni markkina ei todennäköisesti riitä 331 kauppaan kuukaudessa ilman globaalia kävijämäärää.
- Asiakastuki ilman kontaktia: kyllä, ehdollisesti. Kysymykset ratkaistaan tuotesivun usein kysytyillä kysymyksillä (esim. käyttöoikeus ja tiedostomuodot), ilman vastauskanavaa. Hyväksyntöjä: 0 / vko (Inference). Jos ostajalle annetaan viestikanava, arvio on noin 1–2 / vko (Inference: 331 / 50 = 6,6 / kk, eli noin 1,5 / vko).
- Kulut: (a) Myynnistä vähennettävät: Payhipin ilmainen taso perii 5 % myynnistä ja kortinkäsittely noin 2,9 % + 0,30 $ / myynti (https://cartmango.com/payhip-pricing/ ja https://passivekit.com/payhip-pricing/, kolmannen osapuolen tulkinta, hakutulos). Etsyn maksut: 0,20 $ / ilmoitus, 6,5 % myynnistä ja 3 % + 0,25 $ maksusta (https://www.gelato.com/in/blog/etsy-fees, kolmannen osapuolen sivu, hakutulos). (b) Ennen myyntiä: Etsy-ilmoitus 0,20 $ / ilmoitus, jos myynti tehdään Etsyssä. Canva Pro, jonka hinta ei ole varmennettu (unverified). Ilmaisen Canvan riittävyys myyntiin ei ole varmennettu (unverified). Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä. Ehdollinen: Payhip-myynti ilman Canva Pro -sisältöä voi täyttää ehdon (Inference, ei varmennettu).
- Kilpailijat: Globaalit Etsy- ja Payhip-kaupat (esim. https://payhip.com/b/oBnpD). Suomenkielistä kilpailijaa ei löytynyt (no Finnish source found).
- Agentit viikoittain: Pohjien tekeminen, kuvakaappaukset ja kuvaukset. Hyväksyttäviä ulkoisia toimia: noin 2–4 / vko (Inference).
- Rakennusaika: 1–2 kk (Inference).
- Pääriski: Myynnin määrä (331 / kk) on suuri suhteessa pieneen suomalaiseen yleisöön. Canva-lisenssi rajoittaa pohjien myyntiä, kuten yllä on kuvattu.

---

## 4. Suomenkielinen AI-uutiskirje (kuukausitilaus)

- Mitä: Suomenkielinen maksullinen uutiskirje tekoälyn käytöstä suomalaisessa yrityksessä ja työssä. Kirjoitetaan agenttien avulla, omistaja hyväksyy.
- Ostaja ja ongelma: Suomalainen yrittäjä tai esihenkilö, joka haluaa tiivistetyn tiedon tekoälystä suomeksi. Ongelma: ajan puute (Inference, ei lähdettä).
- Kieli ja markkina: Suomi.
- Hinta ja malli: 9,00 € / kk sis. ALV, eli 7,17 € / kk ilman ALV (oma oletus). Ei suomalaista vertailuhintaa löytynyt (no Finnish source found).
- Alusta: Substack on maksuton julkaista, ja se perii 10 % maksullisista tilauksista (https://www.amysuto.com/desk-of-amy-suto/substack-pricing, kolmannen osapuolen sivu, hakutulos; no Finnish source found). Maksunvälityksen kulut eivät ole varmennettu (unverified).
- Laskelma: 5 000 € / 7,17 € = 697,4, pyöristetään 698 tilaajaan. Tarkistus: 698 × 7,17 € = 5 004,66 € / kk ilman ALV.
- Asiakkaat ilman yhteydenottoa: LinkedIn-tekstit, Google-haku suomeksi, ilmainen osa uutiskirjeestä. Inference: 698 maksavaa tilaajaa kuudessa kuukaudessa on hyvin vaikea tavoite ilman olemassa olevaa yleisöä.
- Asiakastuki ilman kontaktia: hyväksynnöin. Tilaajien vastaukset uutiskirjeeseen luonnostellaan agentilla, ja omistaja hyväksyy jokaisen. Arvio: noin 8 hyväksyntää / vko, kun tilaajia on 698 (Inference: 698 / 20 = 34,9 / kk, eli noin 8,1 / vko; sama oletus kuin kohdassa 1).
- Kulut: (a) Myynnistä vähennettävät: Substackin 10 % maksullisista tilauksista (sama lähde kuin yllä, no Finnish source found) ja maksunvälityksen kulut (unverified). (b) Ennen myyntiä tai kuukausittain: AI-API uutiskirjeen kirjoittamiseen agenteilla, hinta ei varmennettu (unverified). Substackin julkaiseminen on maksutonta (sama lähde). Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä.
- Agentit viikoittain: Yksi uutiskirje ja 3–5 someviestiä viikossa. Hyväksyttäviä ulkoisia toimia: noin 3–5 / vko (Inference). Tilaajien vastaukset on kuvattu erikseen yllä.
- Rakennusaika: 1–2 kk (Inference).
- Pääriski: Tilaajien hankinta. Maksunvälityksen palkkiot pienentävät hintaa, ja 10 % alusta-palkkio on jo vähennys.

---

## 5. Suomenkielinen somevideokurssi (kertamaksu)

- Mitä: Itsenäisesti suoritettava verkkokurssi, jossa opetetaan lyhyiden videoiden tekoa tekoälytyökaluilla suomeksi. Video- ja tekstimateriaali, ei henkilökohtaista ohjausta.
- Ostaja ja ongelma: Yrittäjät ja yritysten markkinointihenkilöt, jotka haluavat tehdä somevideoita itse. Ongelma: aika ja osaaminen.
- Kieli ja markkina: Suomi.
- Hinta ja malli: 149,00 € ilman ALV, eli 187,00 € sis. ALV 25,5 % (149 × 1,255 = 186,995, pyöristys 187,00 €). Oma oletus (no Finnish source found).
- Vertailu (suomalaiset hinnat, ilman ALV ja jäsenhinta eroteltuna):
  - Suomen Yrittäjät, somemarkkinointi (etävalmennus): 165 € jäsenille, 265 € muille, ilman ALV (https://www.yrittajat.fi/koulutukset/onnistu-somemarkkinoinnissa-2/, hakutulos).
  - Suomen Yrittäjät, kuukauden somesisällöt (verkkovalmennus): 199 € jäsenille, 299 € muille, ilman ALV (https://www.yrittajat.fi/koulutukset/kuukauden-somesisallot-kerralla-kuntoon/, hakutulos).
  - Aalto-yliopisto, Johdatus tekoälyyn: 350 € ilman ALV (https://www.aalto.fi/fi/elamanlaajuisen-oppimisen-kurssit-ja-ohjelmat/johdatus-tekoalyyn, hakutulos).
- Laskelma: 5 000 € / 149,00 € = 33,6, pyöristetään 34 myyntiin kuukaudessa. Tarkistus: 34 × 149,00 € = 5 066,00 € / kk ilman ALV.
- Asiakkaat ilman yhteydenottoa: Ilmainen lyhyt oppitunti YouTubessa ja Shorts-videot omassa somessa, kurssisivun hakusanat suomeksi. Inference: ilmaisia suomalaisia kursseja on (Microsoft, https://www.microsoft.com/fi-fi/skills-for-jobs/tekoaly.aspx, ilmainen tekoälyn perusteet, hakutulos), mikä laskee maksuhalukkuutta.
- Asiakastuki ilman kontaktia: hyväksynnöin. Kysymyksiin vastataan agentin luonnoksella, ja omistaja hyväksyy jokaisen. Arvio: alle 1 hyväksyntä / vko (Inference: 34 / 50 = 0,7 / kk, eli noin 0,2 / vko). Jos kurssi halutaan täysin kontaktittomaksi, vain usein kysytyt kysymykset kurssisivulla, ilman vastauskanavaa, tuki on kyllä ja hyväksyntöjä 0.
- Kulut: (a) Myynnistä vähennettävät: maksunvälitys tai alusta, esimerkiksi Paddle 5 % + 0,50 USD / checkout-tapahtuma (https://www.paddle.com/pricing, hakutulos, sivu ei avautunut) tai Payhip 5 % (kolmannen osapuolen tulkinta, hakutulos). (b) Ennen myyntiä tai kuukausittain: videoleikkaus- ja tekoälytyökalut sekä kurssialusta, joiden hinnat eivät ole varmennettuja (unverified). Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä.
- Kilpailijat: Yrittäjät, Aalto ja Microsoft, linkit yllä.
- Agentit viikoittain: Videoleikkaus, materiaalin päivitys ja kurssisivun ylläpito. Hyväksyttäviä ulkoisia toimia, kysymykset mukaan lukien: noin 4–6 / vko (Inference).
- Rakennusaika: 2–4 kk (Inference).
- Pääriski: Kurssin tekemiseen kuluu aikaa, ja kertaostot vaativat jatkuvaa uusien kauppojen hankintaa. Kilpailu on jo maksutonta.

---

## 6. Englanninkielinen AI-promptipaketti tai somepohjapaketti (globaali, kertamaksu)

- Mitä: Englanninkieliset promptit ja pohjat sisällöntuottajille. Myydään Etsyn tai Payhipin kautta.
- Ostaja ja ongelma: Englanninkieliset sisällöntuottajat ja pienet yritykset, jotka haluavat valmiit kehotteet sisällön tekoon.
- Kieli ja markkina: Englanti, globaali.
- Hinta ja malli: 19,00 € ilman ALV (oma oletus; no Finnish source found). Vertailu: Payhip-myyjän 30 pohjan someryhmä 9,99 $ (https://payhip.com/b/oBnpD, hakutulos; no Finnish source found). Brändipaketit 37–97 $ (https://payhip.com/blog/how-to-sell-canva-templates/, hakutulos, tiivistelmä, unverified; no Finnish source found).
- Laskelma: 5 000 € / 19,00 € = 263,2, pyöristetään 264 kauppaan kuukaudessa. Tarkistus: 264 × 19,00 € = 5 016,00 € / kk ilman ALV.
- Maksujen jälkeen (Inference, oletus että Payhipin ilmainen taso ja kortti ovat voimassa, dollari = euro, ei varmennettu): 19,00 € − 5 % (0,95 €) − 2,9 % + 0,30 (0,85 €) = 17,20 € / kauppa, eli 5 000 € / 17,20 € = 290,7 → 291 kauppaa kuukaudessa nettona. Lähteet: Payhipin palkkiot kolmannen osapuolen sivuilta (ks. kohta 3).
- Asiakkaat ilman yhteydenottoa: Etsyn oma haku (alusta tuo kävijät) ja englanninkieliset TikTok-videot. Etsyn haku on ilmainen kanava, mutta kilpailu on suurta (Inference).
- Asiakastuki ilman kontaktia: kyllä, ehdollisesti. Usein kysytyt kysymykset tuotesivulla, ei vastauskanavaa. Hyväksyntöjä: 0 / vko (Inference). Jos ostajalle annetaan viestikanava, arvio on noin 1 / vko (Inference: 264 / 50 = 5,3 / kk, eli noin 1,2 / vko).
- Kulut: (a) Myynnistä vähennettävät: Payhipin ilmainen taso 5 % + kortinkäsittely (kolmannen osapuolen tulkinta, hakutulos). Etsy 6,5 % + 3 % + 0,25 $ maksusta (https://www.gelato.com/in/blog/etsy-fees, kolmannen osapuolen sivu, hakutulos). (b) Ennen myyntiä: Etsy-ilmoitus 0,20 $ / ilmoitus (sama lähde), joka maksetaan ennen ensimmäistä myyntiä. Canva Pro, jos pohjat tehdään Canvalla (hinta ei varmennettu, unverified). AI-työkalut kuvien ja promptien tekoon (hinta ei varmennettu, unverified). Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä. Ehdollinen: Payhip-myynti ilman Etsy-ilmoitusta ja ilman maksullisia työkaluja voi täyttää ehdon (Inference, ei varmennettu).
- Kilpailijat: Etsy- ja Payhip-myyjät (esim. https://payhip.com/b/oBnpD). Myyntimäärät eivät ole varmennettuja (unverified).
- Agentit viikoittain: Pohjien ja promptien päivitys, kuvien tekeminen, listausten ylläpito. Hyväksyttäviä ulkoisia toimia: noin 2–3 / vko (Inference).
- Rakennusaika: 1–2 kk (Inference).
- Pääriski: Matala hinta vaatii paljon kauppoja (264 / kk, 291 nettona). Canva-lisenssi rajoittaa pohjien myyntiä tiedostoina, jos käytetään Pro-sisältöä (ks. kohta 3, hakutulos). Alustan palkkiot ja mahdollinen EU-ALV pienentävät tuloa.

---

## Vertailutaulukko

Hinnat ja kauppamäärät ovat samat kuin edellä olevissa laskelmissa. Hyväksynnät ja rakennusaika ovat arvioita (Inference).

| Nro | Tuote | Kieli | Malli | Hinta ilman ALV | Kauppoja tai tilaajia / kk (5 000 €) | Pääkanava | Hyväksyntöjä / vko (Inference) | Rakennusaika (Inference) | Pääriski | Kontaktiton tuki | 0 € ennen myyntiä |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Suomenkielinen AI-äänikumppani | suomi | kuukausitilaus | 7,89 € | 634 | oma some, Google suomeksi | 4–8 | 3–6 kk | laatu suomeksi, Replika ja Character.ai | hyväksynnöin | ei |
| 2 | Englanninkielinen AI-sanelu | englanti | kuukausitilaus | 12,00 € | 417 | LinkedIn, TikTok, haku | 3–6 | 4–9 kk | isot kilpailijat, ilmainen taso | hyväksynnöin | ei |
| 3 | Suomenkieliset somepohjat | suomi | kertamaksu | 15,14 € | 331 | oma some | 2–4 | 1–2 kk | kysyntä suomalaisella markkinalla, Canva-lisenssi | kyllä | ei |
| 4 | Suomenkielinen AI-uutiskirje | suomi | kuukausitilaus | 7,17 € | 698 | LinkedIn, haku | 3–5 | 1–2 kk | tilaajien hankinta | hyväksynnöin | ei |
| 5 | Suomenkielinen somevideokurssi | suomi | kertamaksu | 149,00 € | 34 | oma some, YouTube | 4–6 | 2–4 kk | ilmainen kilpailu Yrittäjien ja Microsoftin kanssa | hyväksynnöin | ei |
| 6 | Englanninkielinen promptipaketti | englanti | kertamaksu | 19,00 € | 264 (291 nettona) | Etsy, Payhip, TikTok | 2–3 | 1–2 kk | hinta, palkkiot, lisenssi | kyllä | ei |

Sarakkeiden merkitys:
- Kontaktiton tuki: kyllä = tuki hoituu tuotesivun itsepalvelulla ilman vastauskanavaa. Hyväksynnöin = agentti luonnostelee, omistaja hyväksyy jokaisen vastauksen. Ei = vaatii jatkuvaa vastaamista. Rivien 3 ja 6 kyllä on ehdollinen, ks. kohdat 3 ja 6.
- 0 € ennen myyntiä: kyllä = lähteissä ei ole kulua ennen ensimmäistä myyntiä. Ei = vähintään yksi kulu ennen myyntiä tai nollakulun osoittaminen ei onnistunut lähteillä. Rivit 3 ja 6 voivat täyttää ehdon, jos myynti on Payhipissä ja sisältö tehdään ilman maksullisia työkaluja (Inference, ei varmennettu).

Inference: Kun otetaan huomioon 6 kuukauden aikaraja ja se, että tuote pitää olla myytävä ennen kasvuvaihetta, vaihtoehdot 3, 4 ja 6 ovat nopeimpia rakentaa. Vaihtoehdot 1 ja 2 vaativat enemmän rakentamista ja tuovat enemmän hyväksyntöjä. Vaihtoehto 5 on suurimmalla hinnalla ja pienimmällä kauppamäärällä, mutta siinä on kilpailu ilmaisten kurssien kanssa.

---

## Sources

1. Tilastokeskus, Väestön tieto- ja viestintätekniikan käyttö 2025 (internet 94 %, 16–89-vuotiaat) https://stat.fi/fi/julkaisu/cm17ljoxe8rp907w135dayxbu (hakutulos, sivua ei avattu) (accessed 2026-12-15)
2. Tilastokeskus, Väestön tieto- ja viestintätekniikan käyttö 2026 (sosiaalinen media 76 %, videot 74 %) https://stat.fi/fi/julkaisu/cmfpf8mo31jmt08vxvb2rpui1 (hakutulos, sivua ei avattu) (accessed 2026-12-15)
3. Tilastokeskus, Generatiivista tekoälyä käyttäneiden osuus nousi 41 prosenttiin https://stat.fi/julkaisu/cmh32zpp67l1z07w6yfukiiqd (hakutulos, sivua ei avattu) (accessed 2026-12-15)
4. Verohallinto, Tele-, lähetys- ja sähköisten palvelujen arvonlisäverotus (25,5 %, OSS) https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/ (hakutulos, sivua ei avattu) (accessed 2026-12-15)
5. Yrittäjät, Onnistu somemarkkinoinnissa (165 € / 265 € + alv) https://www.yrittajat.fi/koulutukset/onnistu-somemarkkinoinnissa-2/ (hakutulos, sivua ei avattu) (accessed 2026-12-15)
6. Yrittäjät, Kuukauden somesisällöt kerralla kuntoon (199 € / 299 € + alv) https://www.yrittajat.fi/koulutukset/kuukauden-somesisallot-kerralla-kuntoon/ (hakutulos, sivua ei avattu) (accessed 2026-12-15)
7. Aalto-yliopisto, Johdatus tekoälyyn (350 € + alv) https://www.aalto.fi/fi/elamanlaajuisen-oppimisen-kurssit-ja-ohjelmat/johdatus-tekoalyyn (hakutulos, sivua ei avattu) (accessed 2026-12-15)
8. Microsoft Skills for Jobs, Tekoäly (ilmainen) https://www.microsoft.com/fi-fi/skills-for-jobs/tekoaly.aspx (hakutulos, sivua ei avattu) (accessed 2026-12-15)
9. tech-insider.org, Meta AI vs ChatGPT vs Gemini vs Claude 2026 (ChatGPT Plus 23 €/kk EU, heikko lähde) https://tech-insider.org/fi/meta-ai-vs-chatgpt-vs-gemini-vs-claude-tekoalyavustajat-2026/ (hakutulos) (accessed 2026-12-15)
10. eesel.ai, Replika AI pricing 2026 (kolmannen osapuolen) https://www.eesel.ai/blog/replika-ai-pricing (hakutulos) (accessed 2026-12-15)
11. eesel.ai, Character AI pricing 2026 (kolmannen osapuolen) https://www.eesel.ai/en/blog/character-ai-pricing (hakutulos) (accessed 2026-12-15)
12. Scribe, Replika Review 2026 (toissijainen, 5 M € sakko) https://scribehow.com/o/3p-8bZkwTZO7rqtQR1HGSw/page/Replika_Review_2026_The_AI_Companion_That_Got_Fined_euro5M__Is_It_Still_Worth_Using__siVxaR7TShSgBhaRaZ6osg (hakutulos) (accessed 2026-12-15)
13. Wispr Flow, pricing https://wisprflow.ai/pricing (hakutulos, sivu ei avattu kokonaan) (accessed 2026-12-15)
14. Willow, Wispr Flow review (ilmainen taso, Willow 15 $/kk) https://willowvoice.com/blog/wispr-flow-worth-it-review (hakutulos) (accessed 2026-12-15)
15. Superwhisper, Wispr Flow vs Superwhisper pricing https://superwhisper.com/vs/wispr-flow/pricing (hakutulos) (accessed 2026-12-15)
16. Soniox, Finnish dictation pages (toimittajan oma väite) https://soniox.com/soniox-app/for/consultants-dictate-deliverables-in-finnish (hakutulos) (accessed 2026-12-15)
17. Payhip, 30-template social media bundle listing https://payhip.com/b/oBnpD (hakutulos) (accessed 2026-12-15)
18. Payhip blog, How to sell Canva templates in 2026 https://payhip.com/blog/how-to-sell-canva-templates/ (hakutulos) (accessed 2026-12-15)
19. CartMango, Payhip pricing https://cartmango.com/payhip-pricing/ (hakutulos) (accessed 2026-12-15)
20. PassiveKit, Payhip pricing 2026 https://passivekit.com/payhip-pricing/ (hakutulos) (accessed 2026-12-15)
21. Gelato, Etsy fees https://www.gelato.com/in/blog/etsy-fees (hakutulos) (accessed 2026-12-15)
22. Apple Developer, Apple Developer Program enrollment (99 USD / vuosi) https://developer.apple.com/programs/enroll/ (avattu checkerin toimesta, ks. 1b-kaytannot.check.md) (accessed 2026-12-15)
23. Amy Suto, Substack pricing https://www.amysuto.com/desk-of-amy-suto/substack-pricing (hakutulos) (accessed 2026-12-15)
24. Canva, Using Canva to create products for sale (Canva-pohjien myynnin ehdot) https://canva.com/help/using-canva-to-create-products-for-sale/ (hakutulos, tiivistelmä) (accessed 2026-12-15)
25. Google, Play Console Help, rekisteröintimaksu 25 USD https://support.google.com/googleplay/android-developer/answer/112622 (hakutulos) (accessed 2026-12-15)
26. Paddle, pricing https://www.paddle.com/pricing (hakutulos, sivu ei avautunut) (accessed 2026-12-15)

## Gaps

- Suomenkielisiä kilpailijoita ei löytynyt kohdille 1, 3 ja 4 (no Finnish source found). Hinnat 7,89 €, 15,14 € ja 7,17 € ovat omia oletuksia, eivät markkinahintoja.
- Suomenkielisten puhujien määrää ei löytynyt. Suomenkielisen tuotteen markkinakoko on arvio, ei todennettu.
- Hakusanamääriä (Google-haku suomeksi tai englanniksi) ei mitattu. Kanavien toimivuus on Inference.
- Kilpailijoiden myyntimääriä ja käyttäjämääriä ei löytynyt varmennettuna. Kaikki "kauppaa / kk" -arviot ovat KYROBOTin laskelmia, eivät kilpailijoiden tietoja.
- Dollarihintojen muunnos euroiksi on tekemättä (valuuttakurssia ei varmennettu).
- Canva Pro -tilauksen hinta ja se, riittääkö ilmainen Canva myyntipohjiin, eivät löytyneet varmennettuina.
- API-käytön hinnat (puhe, kielimalli, kuvat) eivät löytyneet varmennettuina tässä vaiheessa. Niiden nollakustannus on oletettu epätodennäköiseksi.
- Hostingin ilmaisen tason kaupallinen käyttö ei ole varmennettu kohdille 1 ja 2 (ks. 1b-kaytannot.md, osittain).
- Replika-sakon 5 M € perustuu toissijaiseen lähteeseen. Alkuperäistä päätöstä ei avattu.
- Substackin ja Payhipin palkkiot perustuvat kolmannen osapuolen sivuihin, eivät alkuperäisiin sivuihin.
- Tilastokeskuksen sivut eivät avautuneet tässä ympäristössä. Kaikki luvut ovat hakutulosten tiivistelmistä, ja 76 %:n ja 74 %:n tilastovuosi on epävarma.
- Paddlen ja Google Playn palkkiotaulukot ovat ristiriitaisia tai eivät avautuneet, ks. 1b-kaytannot.md.
- EU-myynnin ALV-käsittely (OSS, kynnysarvot, ostajamaan kanta) on tarkistettava kirjanpitäjältä. Lähde (vero.fi) on hakutuloksen tasolla.
- Rakennusajat ja viikoittaiset hyväksynnät ovat KYROBOTin arvioita (Inference), eivät lähteistä.
- Suurin osa hinnoista on kolmannen osapuolen blogeista tai hakutulosten tiivistelmistä. Ennen päätöstä ne on tarkistettava alkuperäisiltä sivuilta.

## Korjaukset kierros 2

- Kohta 1 (kaikki): lisätty rivit "Asiakastuki ilman kontaktia" ja "Kulut" (a) ja (b), ja rivi "Rikkoo 0 € -ehdon, ellei kuluja makseta myynnistä" silloin kun (b) ei ole nolla.
- Vaihtoehto 1: 634 × 7,89 € = 5 002,26 € (aiempi 5 001,26 € korjattu). Tukiviestit eivät enää ole agenttitehtävä ilman omistajan hyväksyntää.
- Vaihtoehto 2 (englanninkielinen sanelu): tukiviestit, Kulut, Apple 99 USD / vuosi, Google Play 25 USD, ja "no Finnish source found" hintavertailuun.
- Vaihtoehto 3 (somepohjat): tuki FAQ-pohjaisena (ehdollinen kyllä), Kulut, Canva-lisenssi nyt lähteistetty hakutuloksella (Pro-sisältö vain mallilinkkeinä), Etsy-ilmoitus 0,20 $ merkitty ennen myyntiä olevaksi kuluksi.
- Vaihtoehto 4 (uutiskirje): tilaajien vastaukset hyväksynnöin, Kulut, Substackin 10 % merkitty "no Finnish source found" -muotoon.
- Vaihtoehto 5 (somevideokurssi): tukikysymykset hyväksynnöin (alle 1 / vko), Kulut, Paddle ja Payhip lähteistettynä.
- Vaihtoehto 6 (promptipaketti): Etsy-ilmoitus 0,20 $ merkitty ennen myyntiä olevaksi kuluksi, tuki FAQ-pohjaisena (ehdollinen kyllä), Kulut, "no Finnish source found" hintavertailuun.
- Tilastokeskus: jokaiselle luvulle oma tilastovuosi. 41 % ja 94 % vuodelta 2025, 76 % ja 74 % julkaisun nimen mukaan 2026, mutta tilastovuosi unverified. Kaikki merkitty hakutulokseksi, sivua ei avattu.
- Sources: kaikki "accessed" merkitty tilanteeseen "hakutulos, sivua ei avattu". Gumroad (vanha lähde 22) poistettu, koska sitä ei lainattu. Apple-lähde lisätty tilalle.
- Replika-sakko ja Substackin palkkio merkitty "no Finnish source found".
- Canva-lisenssi: rajoitus lähteistetty, ei enää pelkkänä "unverified".
- Vertailutaulukkoon lisätty sarakkeet "Kontaktiton tuki" ja "0 € ennen myyntiä", sarakkeiden merkitys alla.
- Lyhyt vastaus: lisätty kahden rajan tulos.
