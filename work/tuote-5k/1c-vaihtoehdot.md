# Tuote-5k, vaihe 1c, askel 1: tuotevaihtoehdot

Päivä: 2026-12-15. Tavoite: 5 000 € / kk liikevaihto ilman ALV:a, 15.6.2027 mennessä.
Tehty: 10 verkkohakua (budjetti enintään 12). Ei tilejä, ei julkaisuja, ei yhteydenottoja.
Jätetty pois, koska hylätty: Tekla/Revit-määrälaskenta ja somevideokurssi. Vaihtoehdot 1b:stä (AI-ääni, englanninkielinen sanelu, somepohjat, AI-uutiskirje, promptipaketti) eivät ole mukana uudelleen.

## Lyhyt vastaus

Kuusi ehdokasta testattiin kuudella rajoitteella. Kärjessä (Inference): A, suomenkielinen Google Sheets -taloustyökalu freelancereille, ja F, suomenkielinen avoimen datan CSV-paketti yrityksille.

Kumpaakaan ei ole todennettu kysynnällä. Yhdestäkään ehdokkaasta ei löytynyt kysyntälukua. Lisäksi yksikään ehdokas ei läpäise rajoitteita 2 ja 4 varmasti: ostajaviestien kanavia ei ole luettu, ja agenttien AI-kulut eivät ole hinnoiteltuna.

## Yhteiset oletukset ja laskenta

- ALV: Suomen kanta 25,5 % (Verohallinto, hakutulos, sivu ei avautunut; lähde kirjattu tiedostoon /home/user/taitomaatti/work/tuote-5k/1b-vaihtoehdot.md, kohta "Laskentakaava"). Hinta ilman ALV = hinta ALV:n kanssa / 1,255. Vanhemmassa ohjeessa mainitaan 24 %, ristiriita on kirjattu tiedostoon /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md, kohta 1.
- EU-kuluttajamyynti: OSS tai merchant of record, 10 000 € raja. Lähde ja epävarmuus: /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md, kohta 1 (HE 78/2026 ei varmennettu). Tämä ei ole ALV-neuvo; kirjanpitäjän tarkistus on tarpeen.
- Laskentakaava: myytävät kappaleet = 5 000 € / hinta ilman ALV, pyöristys ylöspäin.
- Kulut eivät vähennä liikevaihtoa vaan on kirjattu erikseen.
- Alustamaksut, kaikki kolmannen osapuolen tai hakutuloksen tiivistelmiä, ei alkuperäisiltä sivuilta:
  - Payhip ilmainen taso: 5 % + kortti noin 2,9 % + 0,30 $ (/home/user/taitomaatti/work/tuote-5k/1b-vaihtoehdot.md kohta 3; https://cartmango.com/payhip-pricing/ , kolmannen osapuolen tulkinta).
  - Gumroad: 10 % + 0,50 $ per myynti, kortinkäsittely erikseen. Useat blogit ovat samaa mieltä, Gumroadin oma sivu ei ole luettu (https://checkoutpage.com/blog/gumroad-fees , hakutulos; https://sellfy.com/blog/gumroad-pricing/ , hakutulos).
  - Paddle: 5 % + 0,50 $ per checkout (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 2; https://www.paddle.com/pricing ei avautunut).
  - Stripe Managed Payments: 3,5 % + tavallinen maksukulu (https://support.stripe.com/questions/managed-payments-pricing , hakutulos, päivämäärää ei nähty).
  - Lemon Squeezy: ei käytetä. Useat hakutulokset kertovat, että uudet kaupat suljettiin 16.11.2026 ja maksut loppuvat 31.3.2027 (https://checkoutpage.com/blog/lemon-squeezy-shutting-down , hakutulos; https://pricingsaas.com/companies/lemonsqueezy/diffs/2026W48 , hakutulos). Lemonin omaa ilmoitusta ei avattu (unverified).
  - Etsy: 0,20 $ listausmaksu per ilmoitus (https://help.etsy.com/hc/en-us/articles/360035902374-Etsy-Fee-Basics , vain katkelma; 6,5 % myyntimaksu kolmannen osapuolen lähde). Listausmaksu rikkoo rajoitteen 4, joten Etsy ei ole kärjessä.
  - Chrome Web Store: 5 $ kertarekisteröinti (https://developer.chrome.com/docs/webstore/register?hl=en , hakutulos; summa tulee vuoden 2020 ilmoituksesta https://blog.chromium.org/2020/03/new-developer-dashboard-and.html?m=0 ). Nykyinen summa ei vahvistunut (unverified).
- Dollareita ei ole muunnettu euroiksi, koska valuuttakurssia ei ole varmistettu. Dollarilaskelmissa kurssi on oletettu 1:1, ja se on merkitty.
- Rajoite 6 mitataan hyväksyntöinä kuukaudessa. Merkintä yes = alle 15 erillistä hyväksyntää kk (oletusraja, Inference). no = yli 15 tai automaattinen lähetys ilman erillistä hyväksyntää. unclear = ei selvää.

## Ehdokas A: suomenkielinen Google Sheets -taloustyökalu freelancereille

- Mitä: Taulukkopohja laskutukseen, kulujen seurantaan ja kuukausiyhteenvetoon, suomenkielinen käyttöliittymä. Myydään latauslinkkinä tai taulukkokopiona.
- Ostaja: suomalaiset freelancerit ja yksinyrittäjät, jotka eivät halua maksaa erillistä taloushallintoohjelmaa.
- Hinta: 14,90 € sis. ALV, eli 11,87 € ilman ALV (14,90 / 1,255 = 11,873). Oma oletus, ei markkinahinta (no Finnish source found).
- Laskelma: 5 000 / 11,87 = 421,2, pyöristys 422 myyntiä kk. Tarkistus: 422 × 11,87 = 5 008,14 €.
- Kulut: Payhip-ilmainen taso noin 1,48 € per myynti (14,90 × 0,079 + 0,30 = 1,48 €, perustuu kolmannen osapuolen tietoihin). Kiinteää kuukausimaksua ei löytynyt lähteistä. Google-tili ja Sheets ovat ilmaisia (unverified, ei tarkistettu). Agenttien AI-kulut: ks. Gaps.
- Kilpailu: ilmaisia suomenkielisiä Excel-laskutuspohjia on (WPS, https://www.wps.com/fi-FI/template/invoice-templates-for-excel/ , sivu fi-FI, ilmainen lataus; kustannuspohjat https://www.wps.com/fi-FI/template/cost-spreadsheet/). Maksullista suomenkielistä taloustaulukkoa ei löytynyt (no Finnish source found). Hinta kilpailee ilmaisten kanssa.
- Ostajat ilman maksettua mainontaa: Google-haku suomeksi, Payhipin oma haku (ei varmistettu), oma some. Hakusanamääriä ei mitattu (unverified). Kanavan toimivuus on Inference.

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Taulukkotuote, ei rakennusalan palvelu (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Staattinen FAQ ja pakolliset myyjätiedot sallittu. Payhipin ostajaviestien kanava ei ole luettu, ja käyttöohjeeseen tulee kysymyksiä. |
| 3. Agentit tekevät, omistaja ei näy | yes | Tuote ja kuvat ilman kasvoja ja ääntä. Myyjänimi KYROBOT (Inference). Tilin omistajatiedot ovat lukematta. |
| 4. 0 € työkaluihin ja mainontaan | unclear | Ei kiinteää kuukausimaksua lähteissä, mutta prosenttimaksut ovat voimassa (ks. yllä). Agenttien AI-kulut eivät ole hinnoiteltuina. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Kaavat voi testata koodilla tai taulukkolaskennalla (Inference, työkalua ei ole kokeiltu sandboxissa). Payhipin lataussivun ehdot ovat lukematta, joten julkaisuvaihe on epävarma. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk ilman somea. Noin 13 / kk, jos 3 postausta viikossa (Inference). |

- Pääriski: ilmainen kilpailu ja 422 myyntiä kuukaudessa ilman mainontaa, suomalaisella markkinalla, jonka koko ei ole tiedossa.

## Ehdokas B: suomenkielinen tulostettava vuosikalenteri (PDF)

- Mitä: A4-PDF, jossa on vuosi-, kuukausi- ja viikkonäkymät sekä Suomen pyhäpäivät. Myydään latauksena.
- Ostaja: suomalaiset kotitaloudet ja pienyrittäjät, jotka tulostavat kalenterin.
- Hinta: 9,90 € sis. ALV, eli 7,89 € ilman ALV (9,90 / 1,255 = 7,888). Oma oletus (no Finnish source found).
- Laskelma: 5 000 / 7,89 = 633,7, pyöristys 634 myyntiä kk. Tarkistus: 634 × 7,89 = 5 002,26 €.
- Kulut: Payhip-ilmainen taso noin 1,08 € per myynti (9,90 × 0,079 + 0,30, kolmannen osapuolen tiedot). Ennen myyntiä ei kuluja lähteissä.
- Pyhäpäivät: Info Norden (https://www.norden.org/fi/info-norden/suomen-pyhapaivat , suomenkielinen sivu) luettelee uudenvuodenpäivän, loppiaisen, pääsiäisen, vappupäivän, pyhäinpäivän, itsenäisyyspäivän, joulupäivän ja tapaninpäivän. Helatorstai ja helluntai eivät näy hakutuloksen tiivistelmässä (unverified). Lakiperustaa ei varmistettu, koska Finlex-haku ei tuottanut voimassa olevaa pyhäpäivälakia.
- Kilpailu: suomalaisia maksullisia kalentereita ei haettu (Gap).
- Ostajat ilman maksettua mainontaa: Pinterest ja some-postaukset, Google-haku suomeksi. Kanava ei ole mitattu.
- Kausiluonteisuus: Inference: kalenterit myydään todennäköisesti eniten loppuvuodesta, joten 634 kpl / kk ei ehkä toteudu tasaisesti.

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Tulostettava PDF (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | FAQ sallittu. Virheilmoitukset tai tulostusongelmat voivat tulla yhteydenottoina, eikä ostajakanavaa ole luettu. |
| 3. Agentit tekevät, omistaja ei näy | yes | Ei kasvoja eikä ääntä (Inference). |
| 4. 0 € | unclear | Payhip-prosentti ja kortti (ks. yllä). Agenttien AI-kulut eivät ole hinnoiteltuina. |
| 5. Laatu tarkistettavissa sandboxissa | yes | PDF voidaan renderöidä kuviksi ja pyhäpäivät sekä viikkonumerot tarkistaa laskennalla (Inference). Lataussivun ehdot ovat lukematta. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk ilman somea, noin 13 / kk, jos 3 postausta viikossa (Inference). |

- Pääriski: kausiluonteinen kysyntä, jota ei ole mitattu, ja pyhäpäivälistan kattavuus, jota ei ole varmennettu lainsäädännöstä.

## Ehdokas C: englanninkielinen KDP-tehtäväkirja (e-kirja)

- Mitä: englanninkielinen 30 päivän suunnittelutehtäväkirja pienyrittäjälle, e-kirjana Amazon KDP:n kautta. Osa sisällöstä voi olla AI-avusteista, joten AI-ilmoitus on tehtävä (ks. alla).
- Ostaja: englanninkieliset pienyrittäjät ja freelancerit, jotka ostavat Kindle-kirjoja.
- Hinta: 6,99 $ (list price, oma oletus). KDP:n 70 % -valinnan hinta-alue on 2,99-12,99 $ 7.7.2026 alkaen (https://kdp.amazon.com/us_US/help/topic/G200644210 , hakutuloksen tiivistelmä, ei avattu).
- Korvaus: KDP:n mukaan 70 %-valinta lasketaan list-hinnasta ilman ALV:a, miinus toimituskulu (noin 0,06 $ per kappale; sama lähde). Kaksi lukua: 0,70 × 6,99 − 0,06 = 4,83 $ per myynti (laskelma).
- Laskelma: 5 000 € / 4,83 $ = 1 035,2. Jos 1 $ = 1 € (oletus, ei varmennettu), 1 036 myyntiä kk. Yleinen kaava: myyntimäärä = 5 000 / (4,83 × valuuttakurssi). Tarkistus: 1 036 × 4,83 = 5 004,28 $.
- Kulut: julkaisumaksu ei ole vahvistettu (unverified). Toimituskulu on jo laskelmassa.
- AI-ilmoitus: KDP:n sisältöohjeen mukaan AI-generoidusta sisällöstä on ilmoitettava julkaistaessa, ja AI-avusteisen sisällön ilmoitus ei ole pakollinen (https://kdp.amazon.com/en_US/help/topic/G200672390 ja https://kdp.amazon.com/en_US/help/topic/G200672410 , hakutulokset, sivuja ei avattu). Ilmoitus on julkaisuvaihe, joka vaatii omistajan hyväksynnän.
- Ostajat ilman maksettua mainontaa: Amazonin oma haku ja englanninkielinen some. Kilpailu on suurta (Inference). Myyntimääriä ei löytynyt (unverified).

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Kirja, ei rakennusalaa (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Ostajan kysymykset menevät Amazonille, mutta myyjän kanavaa ei ole luettu. Yhteystiedot ovat pakolliset. |
| 3. Agentit tekevät, omistaja ei näy | unclear | Pen name on mahdollinen (Inference), mutta KDP-tilin omistajatietojen ja verotietojen vaatimukset ovat lukematta. |
| 4. 0 € | unclear | Julkaisumaksu ei ole vahvistettu, AI-kulut eivät ole hinnoiteltuina. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Faktat ja kielioppi voi tarkistaa, mutta lukijan arvoa ei voi mitata. KDP-lataussivun ehdot ovat lukematta. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk ilman somea. Julkaisu ja AI-ilmoitus ovat yhden kirjan kertavaiheita (Inference). |

- Pääriski: 1 036 myyntiä kk ilman mainontaa on hyvin suuri määrä englanninkielisellä markkinalla, jossa kilpailu on kova (Inference). AI-ilmoituksen seuraukset eivät ole varmennettuja, koska hakutuloksissa oli vain kolmannen osapuolen väitteitä.

## Ehdokas D: englanninkielinen Chrome-lisäosa (kertaosto)

- Mitä: paikallisesti toimiva Chrome-lisäosa ilman palvelinta, yksi rajattu tehtävä. Ei AI-API-kutsuja.
- Ostaja: englanninkieliset Chrome-käyttäjät, jotka etsivät työkalua Chrome Web Storesta.
- Hinta: 4,99 $ kertaosto (oma oletus).
- Laskelma: 5 000 / 4,99 = 1 002,0. Tarkistus: 1 002 × 4,99 = 4 999,98. Pyöristys 1 003 myyntiä kk (1 $ = 1 € -oletus, ALV ei käsitelty).
- Kulut: 5 $ kertarekisteröinti (https://developer.chrome.com/docs/webstore/register?hl=en , hakutulos; summa vuoden 2020 lähteestä, unverified). Maksukulut Chrome Web Store -maksuissa eivät löytyneet (unverified). Rekisteröinti rikkoo rajoitteen 4.
- Ostajat ilman maksettua mainontaa: Chrome Web Storen haku. Hakusanamääriä ei mitattu.

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Ohjelmistotuote, ei rakennusalaa (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Kauppa vaatii tukiosoitteen ja arvostelut tulevat näkyviin. Tämä ei ole luettu. |
| 3. Agentit tekevät, omistaja ei näy | yes | Ei kasvoja eikä ääntä (Inference). Kehittäjätilin omistajatiedot ovat lukematta. |
| 4. 0 € | no | 5 $ kertarekisteröinti (lähde ks. yllä). |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Lisäosan testit voi ajaa selainautomaatiolla (Inference). Kauppaan lataus on web-käyttöliittymän kautta, ja sen ehtoja ei ole luettu. |
| 6. Omistajan hyväksynnät | yes | Päivitykset 1-2 / kk, ilman somea (Inference). |

- Pääriski: 1 003 myyntiä kk on vaikea määrä yhdelle lisäosalle, ja markkina on kilpaileva (Inference). Lisäosan arvo ei ole mitattu.

## Ehdokas E: staattinen verkkotyökalu, vuosilisenssi

- Mitä: selainpohjainen työkalu, joka toimii ilman palvelinta (esim. laskun luonti suomalaiselle yritykselle). Lisenssi maksetaan vuosimaksuna, ja avain tuodaan työkaluun.
- Ostaja: suomalaiset pienyritykset ja toimistot, jotka laskuttavat.
- Hinta: 49 € sis. ALV / v, eli 39,04 € ilman ALV (49 / 1,255 = 39,04). Oma oletus (no Finnish source found).
- Laskelma: 5 000 / 39,04 = 128,1, pyöristys 129 uutta lisenssiä kk. Tarkistus: 129 × 39,04 = 5 035,16 €. Uusiutuvat lisenssit vähentävät uusien myyntien tarvetta myöhemmin (Inference).
- Kulut: Paddle 5 % + 0,50 $ per checkout (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 2, kolmannen osapuolen lähde). Yhden myynnin kulu on noin 2,95 $ (49 × 0,05 + 0,50, dollari = euro -oletus). Hosting: Vercelin ilmainen taso ei salli kaupallista käyttöä, Netlifyn ja Cloudflaren ehdot ovat epävarmoja (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 4).
- Ostajat ilman maksettua mainontaa: Google-haku suomeksi. Kilpailijat: ilmaiset laskupohjat (WPS, ks. A), maksulliset taloushallintoohjelmat (ei haettu, Gap).

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Ohjelmistotuote (Inference). |
| 2. Ei asiakasyhteydenottoa | no | Ohjelmiston virhetilanteet ja lisenssiongelmat johtavat yhteydenottoihin (Inference). Pelkkä FAQ ei riitä. |
| 3. Agentit tekevät, omistaja ei näy | yes | Ei kasvoja eikä ääntä (Inference). |
| 4. 0 € | unclear | Paddle-prosentti ja hosting-ehdot ovat epävarmoja. Agenttien AI-kulut eivät ole hinnoiteltuina. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Koodin testit voi ajaa sandboxissa (Inference). Laskentasääntöjen oikeellisuus vaatii asiantuntijan tarkistuksen, eikä sitä voi tehdä pelkillä agenteilla. |
| 6. Omistajan hyväksynnät | unclear | Automaattiset lisenssisähköpostit lähtevät ilman erillistä hyväksyntää, jos hyväksyntä kattaa mallin. Jos jokainen lähetys vaatii hyväksynnän, ehdokas ei täytä rajoitetta (ks. kohta 6 ohjeessa). |

- Pääriski: tukikysynnät ja laskentavirheet, joista seuraa vastuuta (Inference). Lisenssiavaimen jakaminen on myös helppo kopioida.

## Ehdokas F: suomenkielinen avoimen datan CSV-paketti yrityksille

- Mitä: siivottu ja dokumentoitu CSV-tiedosto suomalaisten kuntien perustiedoista, lähteenä Tilastokeskuksen avoin data. Mukana skeema ja muutosloki.
- Ostaja: yritykset, konsultit ja toimittajat, jotka tarvitsevat datan valmiina.
- Hinta: 29 € ilman ALV (oma oletus, no Finnish source found). Suomalaisille yritysasiakkaille ALV lisätään laskulle (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 1).
- Laskelma: 5 000 / 29 = 172,4, pyöristys 173 myyntiä kk. Tarkistus: 173 × 29 = 5 017 €.
- Kulut: Payhip-ilmainen taso noin 2,59 € per myynti (29 × 0,079 + 0,30). Gumroad olisi 10 % + 0,50 $ (ks. yllä). Lisenssi: ks. riski.
- Lisenssi: Tilastokeskuksen avoimen datan käyttöehto ei ole tarkistettu. Tämä on ennakkoehto ennen myyntiä (Gap).
- Ostajat ilman maksettua mainontaa: hakusanat "Suomen kunnat data" ja vastaavat (ei mitattu). Kanava on Inference.
- Tilastokeskuksen sivut eivät avautuneet vaiheessa 1b (/home/user/taitomaatti/work/tuote-5k/1b-vaihtoehdot.md, lähteet 1-3).

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Datatuote (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Datakysymyksiä tulee, eikä ostajakanavaa ole luettu. FAQ ja yhteystiedot sallittu. |
| 3. Agentit tekevät, omistaja ei näy | yes | Ei kasvoja eikä ääntä (Inference). |
| 4. 0 € | unclear | Payhip-prosentti (ks. yllä). Agenttien AI-kulut eivät ole hinnoiteltuina. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Skeema ja lähdetiedoston vertailu voi tehdä koodilla (Inference). Lähdetiedoston lataus stat.fi:stä ei ole testattu sandboxissa, ja stat.fi-sivut eivät avautuneet vaiheessa 1b. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk, ilman somea (Inference). |

- Pääriski: kysyntää ei ole mitattu, ja sama data voi olla ilmaisena saatavilla. Lisenssi on ratkaistava ennen kuin mitään myydään.

## Vertailu

| Ehdokas | Hinta ilman ALV | Myyntiä / kk (5 000 €) | Rajoitteet: yes / no / unclear | Suurin este |
|---|---|---|---|---|
| A Sheets-taloustyökalu | 11,87 € | 422 | 3 yes, 0 no, 3 unclear | Ilmainen kilpailu |
| B Vuosikalenteri PDF | 7,89 € | 634 | 3 yes, 0 no, 3 unclear | Kausiluonteisuus |
| C KDP-tehtäväkirja | 4,83 $ royalty (70 %) | 1 036 | 2 yes, 0 no, 4 unclear | Määrä, AI-ilmoitus |
| D Chrome-lisäosa | 4,99 $ | 1 003 | 3 yes, 1 no, 2 unclear | 5 $ rekisteröinti, määrä |
| E Staattinen työkalu | 39,04 € / v | 129 | 2 yes, 1 no, 2 unclear, 1 unclear (rajoite 6) | Tukikysynnät |
| F CSV-paketti | 29 € | 173 | 3 yes, 0 no, 3 unclear | Lisenssi, kysyntä |

Laskenta: kaikissa kohdissa 5 000 on jaettu hinnalla ilman ALV:a (tai royaltylla). Pyöristys on ylöspäin.

## Ranking: kaksi kärkeä

Inference: 1. A, suomenkielinen Sheets-taloustyökalu. Sen laatu on helpoimmin tarkistettavissa, kiinteitä kuluja ei ole lähteissä, ja hyväksyntöjä tulee vähän. Vastaan puhuu ilmainen kilpailu ja suuri myyntimäärä.

Inference: 2. F, suomenkielinen CSV-paketti. Sen laatu on tarkistettavissa lähdetiedostoa vastaan, ja myyntimäärä on pienin kärjestä (173). Vastaan puhuu lisenssi, joka on ratkaisematta, ja se, että ostajia ei ole löydetty.

B on lähellä kolmatta sijaa, koska sen laatu on helppo tarkistaa, mutta kausi ja pyhäpäivälistan kattavuus ovat auki.

## Onko tavoite realistinen

Mitä lähteet sanovat:
- Yhdestäkään ehdokkaasta ei löytynyt myyntilukua, kysyntälukua tai kilpailijan myyntilukua. Kaikki kappalemäärät ovat laskelmia eivätkä havaintoja.
- Tilastokeskuksen julkaisu 2025 (https://stat.fi/fi/julkaisu/cm17ljoxe8rp907w135dayxbu , hakutulos, sivu ei avautunut) kertoo internetin käytöstä. Hakutuloksen tiivistelmässä 81 % 35-44-vuotiaista oli ostanut internetistä, mutta digituotteita ei eritelty. Digituotteiden verkko-ostoja ei löytynyt vuodelta 2025 (no Finnish source found).
- Ilmaisia suomenkielisiä kilpailijoita on (WPS, ks. A). Maksullisia suomenkielisiä kilpailijoita ei löytynyt (no Finnish source found).

Inference: jokainen ehdokas tarvitsee 129-1 036 maksavaa ostajaa kuukaudessa ilman mainontaa. Tavoite ei näytä realistiselta 15.6.2027 mennessä ilman mitattua kysyntää. Omistajan noin 10 000 seuraajaa (tehtävän mukaan, ei varmennettu) on mahdollinen lähtökohta, mutta näkyvyyttä ja konversiota ei tunneta. Henkilökohtaisia tilejä ei ole tarkasteltu.

Inference: käytännöllinen ensimmäinen askel olisi kokeilu yhdellä kohteella ja mitatulla konversiolla, ennen kuin kumpaakaan kärkeä rakennetaan täyteen mittaan.

## Sources

1. Verohallinto, Tele-, lähetys- ja sähköisten palvelujen arvonlisäverotus (25,5 %), https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/ (hakutulos, sivu ei avautunut, lähde 1b-vaihtoehdot.md) (accessed 2026-12-15)
2. Tuote-5k 1b, vaihtoehdot ja kulut, /home/user/taitomaatti/work/tuote-5k/1b-vaihtoehdot.md (accessed 2026-12-15)
3. Tuote-5k 1b, käytännöt (ALV, MoR, App storet, hosting), /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md (accessed 2026-12-15)
4. Payhip-hinnasto, kolmannen osapuolen tulkinta, https://cartmango.com/payhip-pricing/ (hakutulos, lähde 1b-vaihtoehdot.md) (accessed 2026-12-15)
5. Gumroad fees 2026, https://checkoutpage.com/blog/gumroad-fees (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
6. Gumroad pricing, https://sellfy.com/blog/gumroad-pricing/ (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
7. Paddle pricing, https://www.paddle.com/pricing (ei avautunut, lähde 1b-kaytannot.md) (accessed 2026-12-15)
8. Stripe Managed Payments pricing, https://support.stripe.com/questions/managed-payments-pricing (hakutulos) (accessed 2026-12-15)
9. Lemon Squeezy is shutting down, https://checkoutpage.com/blog/lemon-squeezy-shutting-down (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
10. Lemonsqueezy stops new sign-ups, https://pricingsaas.com/companies/lemonsqueezy/diffs/2026W48 (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
11. Etsy Fee Basics, https://help.etsy.com/hc/en-us/articles/360035902374-Etsy-Fee-Basics (hakutulos, vain katkelma) (accessed 2026-12-15)
12. Chrome Web Store, Register your developer account, https://developer.chrome.com/docs/webstore/register?hl=en (hakutulos) (accessed 2026-12-15)
13. Chromium Blog, new developer dashboard (2020, 5 $ maksu), https://blog.chromium.org/2020/03/new-developer-dashboard-and.html?m=0 (hakutulos) (accessed 2026-12-15)
14. Amazon KDP, Royalty options and list price bands, https://kdp.amazon.com/us_US/help/topic/G200644210 (hakutulos, tiivistelmä, sivu ei avattu) (accessed 2026-12-15)
15. Amazon KDP, Content Guidelines, AI section, https://kdp.amazon.com/en_US/help/topic/G200672390 (hakutulos, ei avattu) (accessed 2026-12-15)
16. Amazon KDP, AI-generated and AI-assisted content definitions, https://kdp.amazon.com/en_US/help/topic/G200672410 (hakutulos, ei avattu) (accessed 2026-12-15)
17. WPS, ilmaiset Excel-laskupohjat (fi-FI), https://www.wps.com/fi-FI/template/invoice-templates-for-excel/ (hakutulos) (accessed 2026-12-15)
18. WPS, kustannuslaskentapohjat (fi-FI), https://www.wps.com/fi-FI/template/cost-spreadsheet/ (hakutulos) (accessed 2026-12-15)
19. Info Norden, Suomen pyhäpäivät (suomenkielinen), https://www.norden.org/fi/info-norden/suomen-pyhapaivat (hakutulos) (accessed 2026-12-15)
20. Tilastokeskus, Väestön tieto- ja viestintätekniikan käyttö 2025, https://stat.fi/fi/julkaisu/cm17ljoxe8rp907w135dayxbu (hakutulos, sivu ei avautunut) (accessed 2026-12-15)

## Gaps

- Ei yhtään kysyntälukua, hakusanamäärää tai kilpailijan myyntilukua mistään ehdokkaasta. Kaikki kappalemäärät ovat laskelmia.
- Ostajaviestien kanavat ja tilien ehdot (Payhip, Gumroad, KDP, Chrome Web Store, Paddle) eivät ole luettuja. Rajoitteet 2 ja 5 jäävät unclear.
- Agenttien ja AI-API:n kulut eivät ole hinnoiteltuina. Rajoite 4 on unclear kaikilla, paitsi D, jossa on 5 $ kiinteä maksu.
- Chrome Web Storen nykyinen rekisteröintimaksu ja mahdolliset maksukulut eivät vahvistuneet.
- KDP:n julkaisumaksun puuttuminen ja AI-ilmoituksen tarkka teksti vahvistamatta, koska sivuja ei avattu.
- Payhipin, Gumroadin ja Stripen hinnat ovat kolmannen osapuolen tai hakutulosten tiivistelmiä.
- Suomalaisia maksullisia kilpailijoita ei löytynyt ehdokkaille A, B, E ja F (no Finnish source found). Kalenterimarkkinaa ei haettu.
- Digituotteiden verkko-ostoja ei löytynyt Tilastokeskuksen vuoden 2025 luvuista (no Finnish source found).
- Pyhäpäivälakia ei löytynyt voimassa olevana Finlexistä. Lista on Info Norden -sivulta, ja helatorstai ja helluntai ovat auki.
- Tilastokeskuksen avoimen datan käyttöehto (F) ei ole tarkistettu. Ennen myyntiä se on pakollinen tarkistus.
- Verohallinnon sivu ei avautunut, joten 25,5 % perustuu hakutulokseen ja 1b-tiedostoon.
- Lemon Squeezyn sulkeutuminen on useiden kolmannen osapuolen lähteiden varassa, ei Lemonin omilla sivuilla.
- Owner-hyväksyntöjen määrät ovat Inference. Tarkka luku riippuu siitä, miten hyväksyntäprosessi sovitaan.
