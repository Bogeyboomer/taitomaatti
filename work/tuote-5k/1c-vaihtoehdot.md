# Tuote-5k, vaihe 1c, askel 1: tuotevaihtoehdot (kierros 2, korjattu)

Päivä: 2026-12-15. Tavoite: 5 000 € / kk liikevaihto ilman ALV:a, 15.6.2027 mennessä.
Tehty: kierros 1, 10 verkkohakua (budjetti enintään 12). Kierros 2: ei uusia hakuja tähän tiedostoon. Sivut developer.chrome.com ja kdp.amazon.com eivät ratkenneet tästä ympäristöstä, joten niiden kohdat perustuvat tarkistajan mainitsemiin hakutuloksiin (merkitty). Ei tilejä, ei julkaisuja, ei yhteydenottoja.
Jätetty pois, koska hylätty: Tekla/Revit-määrälaskenta ja somevideokurssi. Vaihtoehdot 1b:stä (AI-ääni, englanninkielinen sanelu, somepohjat, AI-uutiskirje, promptipaketti) eivät ole mukana uudelleen.

## Lyhyt vastaus

Korjatun vertailun mukaan kärjessä (Inference) ovat B, suomenkielinen tulostettava vuosikalenteri (PDF), ja F, suomenkielinen avoimen datan CSV-paketti. A on kolmantena. D on hylätty, koska Chrome Web Store ei ota maksuja. E on viidentenä, koska sillä on yksi "no" (rajoite 2).

Kumpaakaan kärkeä ei ole todennettu kysynnällä. Yhdestäkään ehdokkaasta ei löytynyt kysyntälukua. Yksikään ehdokas ei ole varmistettu rajoitteille 2, 3 ja 4: ostajaviestien kanavia, omistajatietojen vaatimuksia ja alustamaksuja ei ole luettu loppuun. Rajoite 3 on nyt "unclear" kaikilla.

## Yhteiset oletukset ja laskenta

- ALV: Suomen kanta 25,5 % (Verohallinto, hakutulos, sivu ei avautunut; lähde kirjattu tiedostoon /home/user/taitomaatti/work/tuote-5k/1b-vaihtoehdot.md, kohta "Laskentakaava"). Hinta ilman ALV = hinta ALV:n kanssa / 1,255. Vanhemmassa ohjeessa mainitaan 24 %, ristiriita on kirjattu tiedostoon /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md, kohta 1.
- Liikevaihtopohja, sama kaikille ehdokkaille: bruttohinta ilman ALV:a, ennen alustamaksuja ja ennen royalty-vähennystä. Kappalemäärä = 5 000 € / bruttohinta ilman ALV:a, pyöristys ylöspäin. Alustamaksut ja royalty ovat kuluja tai tilityksiä, eivät vähennä liikevaihtoa. Inference: tämä on ainoa pohja, jolla vertailu on yhdenmukainen. Tämän pohjan mukaan C:n kappalemäärä on 716, ei 1 036 kuten kierroksella 1.
- Alustamaksujen laskentapohja (onko prosentti bruttohinnasta vai ilman ALV:a) ei ole vahvistettu. Kulut tässä tiedostossa lasketaan ilman ALV:a olevasta hinnasta (Inference).
- EU-kuluttajamyynti: OSS tai merchant of record, 10 000 € raja. Lähde ja epävarmuus: /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md, kohta 1 (HE 78/2026 ei varmennettu). Payhip sanoo hoitavansa EU:n digitaalisen ALV:n, mutta kolmannen osapuolen arvioiden mukaan se ei ole täysi merchant of record (ks. /home/user/taitomaatti/work/tuote-5k/1c-kaytannot.md, kohta 1). Tämä ei ole ALV-neuvo; kirjanpitäjän tarkistus on tarpeen.
- Laskentakaava: myytävät kappaleet = 5 000 € / bruttohinta ilman ALV:a, pyöristys ylöspäin.
- Kulut eivät vähennä liikevaihtoa vaan on kirjattu erikseen.
- Alustamaksut, kaikki kolmannen osapuolen tai hakutuloksen tiivistelmiä, ellei toisin mainita:
  - Payhip: Free Forever 0 $ / kk ja 5 % per myynti. Plus 29 $ / kk ja 2 %. Pro 99 $ / kk ja 0 %. Prosessorin maksut (PayPal, Stripe) erikseen. Lähteet: Payhipin ohje "What are the fees" (https://help.payhip.com/article/102-what-are-the-fees , hakutulos) ja Sellfy-blogi (https://sellfy.com/blog/payhip-pricing/ , kilpailijan blogi, hakutulos). Vahvistettu: 5 % ilmaisella tasolla. Korttimaksu (kolmannen osapuolen väite 2,9 % + 0,30 $) ei vahvistunut, joten sitä ei käytetä laskelmissa (unverified). (no Finnish source found)
  - Gumroad: 10 % + 0,50 $ per myynti, kortinkäsittely erikseen. Useat blogit ovat samaa mieltä, Gumroadin oma sivu ei ole luettu (https://checkoutpage.com/blog/gumroad-fees , hakutulos; https://sellfy.com/blog/gumroad-pricing/ , hakutulos). (no Finnish source found)
  - Paddle: 5 % + 0,50 $ per checkout (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 2; https://www.paddle.com/pricing ei avautunut). (no Finnish source found)
  - Stripe Managed Payments: 3,5 % + tavallinen maksukulu (https://support.stripe.com/questions/managed-payments-pricing , hakutulos, päivämäärää ei nähty). (no Finnish source found)
  - Lemon Squeezy: ei käytetä. Hakutulokset väittävät, että uudet kaupat suljettiin 16.11.2026 ja maksut loppuvat 31.3.2027 (https://checkoutpage.com/blog/lemon-squeezy-shutting-down , hakutulos; https://pricingsaas.com/companies/lemonsqueezy/diffs/2026W48 , hakutulos). Lemonin omaa ilmoitusta ei avattu (unverified). (no Finnish source found)
  - Etsy: 0,20 $ listausmaksu per ilmoitus (https://help.etsy.com/hc/en-us/articles/360035902374-Etsy-Fee-Basics , vain katkelma; 6,5 % myyntimaksu on kolmannen osapuolen lähde). Listausmaksu rikkoo rajoitteen 4, joten Etsy ei ole kärjessä. (no Finnish source found)
  - Chrome Web Store: ei maksuja, ks. D.
- Dollareita ei ole muunnettu euroiksi, koska valuuttakurssia ei ole varmistettu. Dollarilaskelmissa kurssi on oletettu 1:1, ja se on merkitty.
- Rajoite 3, yhtenäinen tulkinta: "yes" vaatisi, että tilin omistajatietojen ja ostajalle näkyvien tietojen vaatimukset on luettu. Kenenkään ehdokkaan kohdalla näitä ei ole luettu loppuun, joten rajoite 3 on "unclear" kaikilla.
- Rajoite 4 ja agenttien AI-kulu, lead-oletus: agentit käyttävät omistajan olemassa olevaa AI-tilausta, joten tuotekohtaista lisäkulua ei ole. (Inference, lead-oletus, ei lähde.) Oletus muuttuu, jos käytetään maksullista API-avainta. Silloin kulu skaalautuu käyttömäärän mukaan (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 4; Anthropicin hinnasto, hakutulos, no Finnish source found; lukuja ei vahvistettu). Oletus ei yksin tee rajoitteesta 4 "yes", koska alustamaksut ovat voimassa.
- Rajoite 6 mitataan hyväksyntöinä kuukaudessa. Merkintä yes = alle 15 erillistä hyväksyntää kk (oletusraja, Inference). no = yli 15 tai automaattinen lähetys ilman erillistä hyväksyntää. unclear = ei selvää.

## Ehdokas A: suomenkielinen Google Sheets -taloustyökalu freelancereille

- Mitä: Taulukkopohja laskutukseen, kulujen seurantaan ja kuukausiyhteenvetoon, suomenkielinen käyttöliittymä. Myydään latauslinkkinä tai taulukkokopiona.
- Ostaja: suomalaiset freelancerit ja yksinyrittäjät, jotka eivät halua maksaa erillistä taloushallintoohjelmaa.
- Hinta: 14,90 € sis. ALV, eli 11,87 € ilman ALV (14,90 / 1,255 = 11,873). Oma oletus, ei markkinahinta (no Finnish source found).
- Laskelma: 5 000 / 11,87 = 421,2, pyöristys 422 myyntiä kk. Tarkistus: 422 × 11,87 = 5 009,14 €.
- Kulut: Payhip Free Forever 5 % = noin 0,59 € per myynti (11,87 × 0,05, Inference: laskentapohja ei vahvistettu). Korttimaksu unverified. Google-tili ja Sheets ovat ilmaisia (unverified, ei tarkistettu). Agenttien AI-kulut: ks. yhteiset oletukset.
- Kilpailu: ilmaisia suomenkielisiä Excel-laskutuspohjia on (WPS, https://www.wps.com/fi-FI/template/invoice-templates-for-excel/ , sivu fi-FI, ilmainen lataus; kustannuspohjat https://www.wps.com/fi-FI/template/cost-spreadsheet/ ). WPS on kansainvälinen palveluntarjoaja, joten sivu ei ole suomalainen lähde (no Finnish source found). Maksullista suomenkielistä taloustaulukkoa ei löytynyt (no Finnish source found). Hinta kilpailee ilmaisten kanssa.
- Ostajat ilman maksettua mainontaa: Google-haku suomeksi, Payhipin oma haku (ei varmistettu), oma some. Hakusanamääriä ei mitattu (unverified). Kanavan toimivuus on Inference.

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Taulukkotuote, ei rakennusalan palvelu (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Staattinen FAQ ja pakolliset myyjätiedot sallittu. Payhipin yhteydenottolomaketta ja kuittiviestin sähköpostia ei saa pois (ks. 1c-kaytannot.md kohta 1). Käyttöohjeeseen tulee kysymyksiä. |
| 3. Agentit tekevät, omistaja ei näy | unclear | Omistajatiedot ja ostajalle näkyvät tiedot lukematta (sama kaikilla). Tuote ja kuvat ilman kasvoja ja ääntä (Inference). |
| 4. 0 € työkaluihin ja mainontaan | unclear | Prosenttimaksu 5 % (vahvistettu) ja korttimaksu (unverified). Ei kiinteää kuukausimaksua Free-tasolla (hakutulos). AI-kulu: lead-oletus. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Kaavat voi testata koodilla tai taulukkolaskennalla (Inference, työkalua ei ole kokeiltu sandboxissa). Payhipin lataussivun ehdot ovat lukematta. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk ilman somea. Noin 13 / kk, jos 3 postausta viikossa (Inference). |

- Pääriski: ilmainen kilpailu ja 422 myyntiä kuukaudessa ilman mainontaa suomalaisella markkinalla, jonka koko ei ole tiedossa.

## Ehdokas B: suomenkielinen tulostettava vuosikalenteri (PDF)

- Mitä: A4-PDF, jossa on vuosi-, kuukausi- ja viikkonäkymät sekä Suomen pyhäpäivät. Myydään latauksena.
- Ostaja: suomalaiset kotitaloudet ja pienyrittäjät, jotka tulostavat kalenterin.
- Hinta: 9,90 € sis. ALV, eli 7,89 € ilman ALV (9,90 / 1,255 = 7,888). Oma oletus (no Finnish source found).
- Laskelma: 5 000 / 7,89 = 633,7, pyöristys 634 myyntiä kk. Tarkistus: 634 × 7,89 = 5 002,26 €.
- Kulut: Payhip Free Forever 5 % = noin 0,39 € per myynti (7,89 × 0,05, Inference). Free-tasolla ei kiinteää kuukausimaksua (hakutulos, help-ohje 102). Ennen myyntiä ei kuluja lähteissä. Korttimaksu unverified.
- Pyhäpäivät: Info Norden (https://www.norden.org/fi/info-norden/suomen-pyhapaivat , suomenkielinen sivu, Pohjoismaiden yhteinen tietopalvelu, ei suomalainen viranomainen: no Finnish source found) luettelee uudenvuodenpäivän, loppiaisen, pääsiäisen, vappupäivän, pyhäinpäivän, itsenäisyyspäivän, joulupäivän ja tapaninpäivän. Helatorstai ja helluntai eivät näy hakutuloksen tiivistelmässä (unverified). Lakiperustaa ei varmistettu, koska Finlex ei ratkennut tästä ympäristöstä. Vuosien 2027 ja 2028 päivämäärät ja liputuspäivät ovat kohdassa 3a tiedostossa 1c-kaytannot.md.
- Kilpailu: suomalaisia maksullisia kalentereita ei haettu (Gap).
- Ostajat ilman maksettua mainontaa: Pinterest ja some-postaukset, Google-haku suomeksi. Kanava ei ole mitattu.
- Kausiluonteisuus: Inference: kalenterit myydään todennäköisesti eniten loppuvuodesta, joten 634 kpl / kk ei ehkä toteudu tasaisesti.

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Tulostettava PDF (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | FAQ sallittu. Payhipin kuittiviestissä näkyy myyjän sähköposti, eikä sen poistoa löytynyt. Virheilmoitukset tai tulostusongelmat voivat tulla yhteydenottoina. |
| 3. Agentit tekevät, omistaja ei näy | unclear | Omistajatiedot lukematta (sama kaikilla). Ei kasvoja eikä ääntä (Inference). |
| 4. 0 € | unclear | Payhipin prosenttimaksu (vahvistettu 5 %), korttimaksu unverified. AI-kulu: lead-oletus. |
| 5. Laatu tarkistettavissa sandboxissa | yes | PDF voidaan renderöidä kuviksi ja pyhäpäivät sekä viikkonumerot tarkistaa laskennalla (Inference). Lataussivun ehdot ovat lukematta. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk ilman somea, noin 13 / kk, jos 3 postausta viikossa (Inference). |

- Pääriski: kausiluonteinen kysyntä, jota ei ole mitattu, ja pyhäpäivälistan kattavuus, jota ei ole varmennettu lainsäädännöstä.

## Ehdokas C: englanninkielinen KDP-tehtäväkirja (e-kirja)

- Mitä: englanninkielinen 30 päivän suunnittelutehtäväkirja pienyrittäjälle, e-kirjana Amazon KDP:n kautta. Osa sisällöstä voi olla AI-avusteista, joten AI-ilmoitus on tehtävä (ks. alla).
- Ostaja: englanninkieliset pienyrittäjät ja freelancerit, jotka ostavat Kindle-kirjoja.
- Hinta: 6,99 $ list price (oma oletus, bruttohinta ilman ALV:a). KDP:n 70 %:n valinnan hinta-alue on 2,99-12,99 $ 7.7.2026 alkaen (https://kdp.amazon.com/us_US/help/topic/G200644210 , hakutuloksen tiivistelmä, ei avattu; tarkistajan mukaan). (no Finnish source found)
- Liikevaihtopohja: 6,99 $ bruttona, ennen Amazonin osuutta, sama pohja kuin muilla ehdokkailla.
- Tilitys (ei liikevaihtoa): 70 % listahinnasta miinus toimituskulu. Toimituskulu riippuu tiedoston koosta. Hakutulosten mukaan Amazon.comissa se on 0,15 $ per MB, ja KDP:n oma 2 MB:n esimerkki maksaa 0,30 $ (tarkistajan mainitsemat KDP-ohjeet G200644210 ja G200634500, hakutulos, ei avattu; unverified). Tiedoston koko ei ole tiedossa, joten arvoa ei lasketa. Laskentakaava: tilitys = 0,70 × hinta − 0,15 $ × MB. Ilman toimituskulua tilitys on 4,89 $ (0,70 × 6,99). Esimerkissä 2 MB tilitys on 4,59 $ (4,89 − 0,30). Jokainen MB vähentää tilitystä 0,15 $.
- Laskelma: 5 000 € / 6,99 $ = 715,3, pyöristys 716 myyntiä kk (1 $ = 1 € oletus, ei varmennettu). Tarkistus: 716 × 6,99 = 5 004,84 $.
- Kulut: julkaisumaksu ei ole vahvistettu (unverified). Toimituskulu on tilityksessä, ei liikevaihdossa.
- AI-ilmoitus: KDP:n sisältöohjeen mukaan AI-generoidusta sisällöstä on ilmoitettava julkaistaessa, ja AI-avusteisen sisällön ilmoitus ei ole pakollinen (https://kdp.amazon.com/en_US/help/topic/G200672390 ja https://kdp.amazon.com/en_US/help/topic/G200672410 , hakutulokset, sivuja ei avattu; no Finnish source found). Ilmoitus on julkaisuvaihe, joka vaatii omistajan hyväksynnän.
- Ostajat ilman maksettua mainontaa: Amazonin oma haku ja englanninkielinen some. Kilpailu on suurta (Inference). Myyntimääriä ei löytynyt (unverified).

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Kirja, ei rakennusalaa (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Ostajan kysymykset menevät Amazonille, mutta myyjän kanavaa ei ole luettu. Yhteystiedot ovat pakolliset. |
| 3. Agentit tekevät, omistaja ei näy | unclear | Pen name on mahdollinen (Inference), mutta KDP-tilin omistajatietojen ja verotietojen vaatimukset ovat lukematta. |
| 4. 0 € | unclear | Julkaisumaksu ei ole vahvistettu. AI-kulu: lead-oletus. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Faktat ja kielioppi voi tarkistaa, mutta lukijan arvoa ei voi mitata. KDP-lataussivun ehdot ovat lukematta. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk ilman somea. Julkaisu ja AI-ilmoitus ovat yhden kirjan kertavaiheita (Inference). |

- Pääriski: 716 myyntiä kk ilman mainontaa englanninkielisellä markkinalla, jossa kilpailu on kova (Inference). AI-ilmoituksen seuraukset eivät ole varmennettuja.

## Ehdokas D: englanninkielinen Chrome-lisäosa (hylätty)

- Mitä: paikallisesti toimiva Chrome-lisäosa ilman palvelinta, yksi rajattu tehtävä.
- Hylkäys: Chrome Web Store ei ota maksuja uusilta maksullisilta kohteilta. Maksullisten kohteiden julkaisu kiellettiin 21.9.2020 (tarkistajan mainitsema lähde https://developer.chrome.com/webstore/cws-payments-deprecation , hakutulos, ei avattu, koska sivu ei ratkennut tästä ympäristöstä). Kauppa ei siis voi myydä lisäosaa. (no Finnish source found)
- Laskelma: ei tehty, koska myyntikanava ei ole olemassa. Kierroksen 1 luvut 4,99 $ ja 1 003 kpl poistettu.
- Kulut: kierroksen 1 väite 5 $ kertarekisteröinnistä ei ole vahvistettu, eikä sitä käytetä. Se ei muuta hylkäystä.
- Rajoitteet 1-6 eivät ratkaise asiaa. D ei ole vertailussa.

## Ehdokas E: staattinen verkkotyökalu, vuosilisenssi

- Mitä: selainpohjainen työkalu, joka toimii ilman palvelinta (esim. laskun luonti suomalaiselle yritykselle). Lisenssi maksetaan vuosimaksuna, ja avain tuodaan työkaluun.
- Ostaja: suomalaiset pienyritykset ja toimistot, jotka laskuttavat.
- Hinta: 49 € sis. ALV / v, eli 39,04 € ilman ALV (49 / 1,255 = 39,04). Oma oletus (no Finnish source found).
- Laskelma: 5 000 / 39,04 = 128,1, pyöristys 129 uutta lisenssiä kk. Tarkistus: 129 × 39,04 = 5 036,16 €. Uusiutuvat lisenssit vähentävät uusien myyntien tarvetta myöhemmin (Inference).
- Kulut: Paddle 5 % + 0,50 $ per checkout (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 2, kolmannen osapuolen lähde). Yhden myynnin kulu on noin 2,45 $ (39,04 × 0,05 + 0,50, Inference: laskentapohja ja dollari = euro -oletus). Hosting: Vercelin ilmainen taso ei salli kaupallista käyttöä, Netlifyn ja Cloudflaren ehdot ovat epävarmoja (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 4).
- Ostajat ilman maksettua mainontaa: Google-haku suomeksi. Kilpailijat: ilmaiset laskupohjat (WPS, ks. A), maksulliset taloushallintoohjelmat (ei haettu, Gap).

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Ohjelmistotuote (Inference). |
| 2. Ei asiakasyhteydenottoa | no | Ohjelmiston virhetilanteet ja lisenssiongelmat johtavat yhteydenottoihin (Inference). Pelkkä FAQ ei riitä. |
| 3. Agentit tekevät, omistaja ei näy | unclear | Omistajatiedot lukematta (sama kaikilla). |
| 4. 0 € | unclear | Paddle-prosentti ja hosting-ehdot ovat epävarmoja. AI-kulu: lead-oletus. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Koodin testit voi ajaa sandboxissa (Inference). Laskentasääntöjen oikeellisuus vaatii asiantuntijan tarkistuksen. |
| 6. Omistajan hyväksynnät | unclear | Automaattiset lisenssisähköpostit lähtevät ilman erillistä hyväksyntää, jos hyväksyntä kattaa mallin. Jos jokainen lähetys vaatii hyväksynnän, ehdokas ei täytä rajoitetta. |

- Pääriski: tukikysynnät ja laskentavirheet, joista seuraa vastuuta (Inference). Lisenssiavaimen jakaminen on myös helppo kopioida.

## Ehdokas F: suomenkielinen avoimen datan CSV-paketti yrityksille

- Mitä: siivottu ja dokumentoitu CSV-tiedosto suomalaisten kuntien perustiedoista, lähteenä Tilastokeskuksen avoin data. Mukana skeema ja muutosloki.
- Ostaja: yritykset, konsultit ja toimittajat, jotka tarvitsevat datan valmiina.
- Hinta: 29 € ilman ALV (oma oletus, no Finnish source found). Suomalaisille yritysasiakkaille ALV lisätään laskulle (/home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md kohta 1).
- Laskelma: 5 000 / 29 = 172,4, pyöristys 173 myyntiä kk. Tarkistus: 173 × 29 = 5 017 €.
- Kulut: Payhip Free Forever 5 % = noin 1,45 € per myynti (29 × 0,05, Inference: laskentapohja). Gumroad olisi 10 % + 0,50 $ (ks. yllä). Korttimaksu unverified.
- Lisenssi: Tilastokeskuksen avoimeen dataan sovelletaan CC BY 4.0 -lisenssiä, lähde on mainittava, ja muiden tuottamiin aineistoihin sovelletaan niiden omia ehtoja (stat.fi käyttöehdot, hakutulos, ei avattu; /home/user/taitomaatti/work/tuote-5k/1c-kaytannot.md kohta 3b). Aineistokohtainen tarkistus on vielä tekemättä ennen myyntiä. Tämä on ennakkoehto.
- Ostajat ilman maksettua mainontaa: hakusanat "Suomen kunnat data" ja vastaavat (ei mitattu). Kanava on Inference.
- Huom: stat.fi ei ratkennut tästä ympäristöstä kierroksella 2, joten lisenssitiedot ovat hakutulosten varassa.

| Rajoite | Tulos | Perustelu |
|---|---|---|
| 1. Ei rakennusalaa | yes | Datatuote (Inference). |
| 2. Ei asiakasyhteydenottoa | unclear | Datakysymyksiä tulee, eikä ostajakanavaa ole luettu. FAQ ja yhteystiedot sallittu. |
| 3. Agentit tekevät, omistaja ei näy | unclear | Omistajatiedot lukematta (sama kaikilla). Ei kasvoja eikä ääntä (Inference). |
| 4. 0 € | unclear | Payhipin prosenttimaksu (vahvistettu 5 %), korttimaksu unverified. AI-kulu: lead-oletus. |
| 5. Laatu tarkistettavissa sandboxissa | unclear | Skeema ja lähdetiedoston vertailu voi tehdä koodilla (Inference). Lähdetiedoston lataus stat.fi:stä ei ole testattu sandboxissa. |
| 6. Omistajan hyväksynnät | yes | 1-2 / kk, ilman somea (Inference). |

- Pääriski: kysyntää ei ole mitattu, ja sama data voi olla ilmaisena saatavilla. Lisenssi on ratkaistava ennen kuin mitään myydään.

## Vertailu

| Ehdokas | Hinta ilman ALV | Myyntiä / kk (5 000 €) | Rajoitteet: yes / no / unclear | Suurin este |
|---|---|---|---|---|
| A Sheets-taloustyökalu | 11,87 € | 422 | 2 yes, 0 no, 4 unclear | Ilmainen kilpailu |
| B Vuosikalenteri PDF | 7,89 € | 634 | 3 yes, 0 no, 3 unclear | Kausiluonteisuus, kysyntä |
| C KDP-tehtäväkirja | 6,99 $ bruttona (tilitys 70 % miinus toimituskulu) | 716 | 2 yes, 0 no, 4 unclear | Määrä, AI-ilmoitus |
| D Chrome-lisäosa | ei myyntikanavaa | hylätty | ei arvioitu | Chrome Web Store ei ota maksuja |
| E Staattinen työkalu | 39,04 € / v | 129 | 1 yes, 1 no, 4 unclear | Tukikysynnät (rajoite 2) |
| F CSV-paketti | 29 € | 173 | 2 yes, 0 no, 4 unclear | Lisenssi, kysyntä |

Laskenta: kaikissa kohdissa 5 000 on jaettu bruttohinnalla ilman ALV:a. Pyöristys on ylöspäin. Rajoite 3 on unclear kaikilla, joten se ei erota ehdokkaita. Taulukko on korjattu kierroksen 1 virheistä (ks. Korjaukset kierros 2).

## Ranking: kaksi kärkeä

Järjestys: ensin vähemmän "no"-merkintöjä, sitten enemmän "yes"-merkintöjä.

1. B, vuosikalenteri PDF: 0 no, 3 yes.
2. F, CSV-paketti: 0 no, 2 yes. Tasatilanne A:n ja C:n kanssa.
3. A, Sheets-taloustyökalu: 0 no, 2 yes.
4. C, KDP-tehtäväkirja: 0 no, 2 yes.
5. E, staattinen työkalu: 1 no, 1 yes.
Hylätty: D.

Tasatilanne (A, C, F; 0 no, 2 yes): ratkaistaan tässä pienemmällä kappalemäärällä eli F (173), A (422), C (716). Inference: tämä on minun valintani, ei sääntö. Lead vahvistaa tai muuttaa sen. Jos ratkaisuksi valitaan esimerkiksi rajoite 5, A on sijalla 2 ja F sijalla 3, koska A:n laatu on tarkistettavissa koodilla ja F:n lisenssi on auki.

Miksi E on ulkona: E:llä on yksi "no" rajoitteessa 2 (tukikysynnät ohjelmiston virheistä ja lisenssiongelmista, Inference). Järjestys ratkaistaan ensin "no"-määrällä, joten yksikin "no" sijoittaa E:n kaikkien ehdokkaiden alapuolelle, joilla ei ole "no"-merkintää. E:n myyntimäärä on pienin (129), mutta se ei ratkaise, koska ensimmäinen sääntö on "no". E:llä on myös vain yksi "yes".

Kierroksen 1 perustelu "F tarvitsee vähiten myyntiä" on poistettu, koska se oli harhaanjohtava: E tarvitsee vähemmän.

## Onko tavoite realistinen

Mitä lähteet sanovat:
- Yhdestäkään ehdokkaasta ei löytynyt myyntilukua, kysyntälukua tai kilpailijan myyntilukua. Kaikki kappalemäärät ovat laskelmia eivätkä havaintoja.
- Tilastokeskuksen julkaisu 2025 (https://stat.fi/fi/julkaisu/cm17ljoxe8rp907w135dayxbu , hakutulos, sivu ei avautunut) kertoo internetin käytöstä. Hakutuloksen tiivistelmässä 81 % 35-44-vuotiaista oli ostanut internetistä, mutta digituotteita ei eritelty. Digituotteiden verkko-ostoja ei löytynyt vuodelta 2025 (no Finnish source found).
- Ilmaisia suomenkielisiä kilpailijoita on (WPS, ks. A). Maksullisia suomenkielisiä kilpailijoita ei löytynyt (no Finnish source found).

Inference: jokainen ehdokas tarvitsee 129-716 maksavaa ostajaa kuukaudessa ilman mainontaa. Tavoite ei näytä realistiselta 15.6.2027 mennessä ilman mitattua kysyntää. Omistajan noin 10 000 seuraajaa (tehtävän mukaan, ei varmennettu) on mahdollinen lähtökohta, mutta näkyvyyttä ja konversiota ei tunneta. Henkilökohtaisia tilejä ei ole tarkasteltu.

Inference: käytännöllinen ensimmäinen askel olisi kokeilu yhdellä kohteella ja mitatulla konversiolla, ennen kuin kumpaakaan kärkeä rakennetaan täyteen mittaan. Ks. 1c-kaytannot.md kohta 5.

## Sources

1. Verohallinto, Tele-, lähetys- ja sähköisten palvelujen arvonlisäverotus (25,5 %), https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/ (hakutulos, sivu ei avautunut, lähde 1b-vaihtoehdot.md) (accessed 2026-12-15)
2. Tuote-5k 1b, vaihtoehdot ja kulut, /home/user/taitomaatti/work/tuote-5k/1b-vaihtoehdot.md (accessed 2026-12-15)
3. Tuote-5k 1b, käytännöt (ALV, MoR, App storet, hosting, peruuttaminen), /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md (accessed 2026-12-15)
4. Payhip-hinnasto, kolmannen osapuolen tulkinta, https://cartmango.com/payhip-pricing/ (hakutulos, lähde 1b-vaihtoehdot.md) (accessed 2026-12-15)
5. Gumroad fees 2026, https://checkoutpage.com/blog/gumroad-fees (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
6. Gumroad pricing, https://sellfy.com/blog/gumroad-pricing/ (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
7. Paddle pricing, https://www.paddle.com/pricing (ei avautunut, lähde 1b-kaytannot.md) (accessed 2026-12-15)
8. Stripe Managed Payments pricing, https://support.stripe.com/questions/managed-payments-pricing (hakutulos) (accessed 2026-12-15)
9. Lemon Squeezy is shutting down, https://checkoutpage.com/blog/lemon-squeezy-shutting-down (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
10. Lemonsqueezy stops new sign-ups, https://pricingsaas.com/companies/lemonsqueezy/diffs/2026W48 (hakutulos, kolmannen osapuolen) (accessed 2026-12-15)
11. Etsy Fee Basics, https://help.etsy.com/hc/en-us/articles/360035902374-Etsy-Fee-Basics (hakutulos, vain katkelma) (accessed 2026-12-15)
12. Chrome Web Store, Register your developer account, https://developer.chrome.com/docs/webstore/register?hl=en (hakutulos, kierros 1; ei enää käytetty laskelmissa) (accessed 2026-12-15)
13. Chrome Web Store, payments deprecation (21.9.2020), https://developer.chrome.com/webstore/cws-payments-deprecation (tarkistajan mainitsema, hakutulos, ei avattu) (accessed 2026-12-15)
14. Amazon KDP, Royalty options and list price bands, https://kdp.amazon.com/us_US/help/topic/G200644210 (hakutulos, tiivistelmä, sivu ei avattu) (accessed 2026-12-15)
15. Amazon KDP, delivery cost per MB and 2 MB example, KDP-ohje G200634500 (tarkistajan mainitsema, hakutulos, ei avattu, osoite ei tarkistettu) (accessed 2026-12-15)
16. Amazon KDP, Content Guidelines, AI section, https://kdp.amazon.com/en_US/help/topic/G200672390 (hakutulos, ei avattu) (accessed 2026-12-15)
17. Amazon KDP, AI-generated and AI-assisted content definitions, https://kdp.amazon.com/en_US/help/topic/G200672410 (hakutulos, ei avattu) (accessed 2026-12-15)
18. WPS, ilmaiset Excel-laskupohjat (fi-FI), https://www.wps.com/fi-FI/template/invoice-templates-for-excel/ (hakutulos) (accessed 2026-12-15)
19. WPS, kustannuslaskentapohjat (fi-FI), https://www.wps.com/fi-FI/template/cost-spreadsheet/ (hakutulos) (accessed 2026-12-15)
20. Info Norden, Suomen pyhäpäivät (suomenkielinen), https://www.norden.org/fi/info-norden/suomen-pyhapaivat (hakutulos) (accessed 2026-12-15)
21. Tilastokeskus, Väestön tieto- ja viestintätekniikan käyttö 2025, https://stat.fi/fi/julkaisu/cm17ljoxe8rp907w135dayxbu (hakutulos, sivu ei avautunut) (accessed 2026-12-15)
22. Payhip, What are the fees (Billing and Upgrading), https://help.payhip.com/article/102-what-are-the-fees (hakutulos, help.payhip.com ei ratkennut tästä ympäristöstä) (accessed 2026-12-15)
23. Sellfy, Payhip Pricing 2026, https://sellfy.com/blog/payhip-pricing/ (hakutulos, kilpailijan blogi) (accessed 2026-12-15)

## Gaps

- Ei yhtään kysyntälukua, hakusanamäärää tai kilpailijan myyntilukua mistään ehdokkaasta. Kaikki kappalemäärät ovat laskelmia.
- Ostajaviestien kanavat ja tilien ehdot (Payhip, Gumroad, KDP, Paddle) eivät ole luettuja loppuun. Rajoitteet 2 ja 5 jäävät unclear.
- Agenttien ja AI-API:n kulut eivät ole hinnoiteltuina. Rajoite 4 on lead-oletuksen varassa (ks. yhteiset oletukset).
- Payhipin korttimaksu (kolmannen osapuolen väite 2,9 % + 0,30 $) ei vahvistunut.
- Chrome Web Store -sivu ja KDP-sivut eivät ratkenneet tästä ympäristöstä. KDP:n toimituskulu (0,15 $/MB) ja Chromen maksujen lopetus ovat tarkistajan mainitsemia hakutuloksia, ei avattuja sivuja.
- KDP:n julkaisumaksu ja AI-ilmoituksen tarkka teksti vahvistamatta.
- Payhipin, Gumroadin ja Stripen hinnat ovat kolmannen osapuolen tai hakutulosten tiivistelmiä.
- Suomalaisia maksullisia kilpailijoita ei löytynyt ehdokkaille A, B, E ja F (no Finnish source found). Kalenterimarkkinaa ei haettu.
- Digituotteiden verkko-ostoja ei löytynyt Tilastokeskuksen vuoden 2025 luvuista (no Finnish source found).
- Pyhäpäivälakia ei löytynyt voimassa olevana Finlexistä. Lista on Info Norden -sivulta, ja helatorstai ja helluntai ovat auki.
- Tilastokeskuksen avoimen datan käyttöehto (F) ei ole tarkistettu aineistokohtaisesti. Ennen myyntiä se on pakollinen tarkistus.
- Verohallinnon sivu ei avautunut, joten 25,5 % perustuu hakutulokseen ja 1b-tiedostoon.
- Lemon Squeezyn sulkeutuminen on useiden kolmannen osapuolen lähteiden varassa, ei Lemonin omilla sivuilla.
- Owner-hyväksyntöjen määrät ovat Inference. Tarkka luku riippuu siitä, miten hyväksyntäprosessi sovitaan.
- Rajoite 3 ei erota ehdokkaita, koska omistajatietoja ei ole luettu. Tämä on tietoinen rajoitus.

## Korjaukset kierros 2:

1. Laskuvirhe A: 422 × 11,87 = 5 009,14 € (oli 5 008,14). Myyntimäärä 422 ennallaan.
2. Laskuvirhe C: alkuperäinen 1 036 × 4,83 = 5 003,88 oli väärin. Koko C-laskelma tehtiin uudelleen yhdellä pohjalla: 716 × 6,99 = 5 004,84 $.
3. Laskuvirhe E: 129 × 39,04 = 5 036,16 € (oli 5 035,16).
4. C toimituskulu: "0,06 $ per kappale" poistettu, koska lähde ei tue sitä. Nyt sääntö: 70 % miinus 0,15 $ per MB (tarkistajan mainitsema, ei avattu). Tiedoston kokoa ei ole arvattu, vaan näytetään kaava ja esimerkki 2 MB (KDP:n oma esimerkki, tarkistajan mukaan, unverified).
5. Liikevaihtopohja: yksi pohja kaikille, bruttohinta ilman ALV:a ennen alustamaksuja. C:n kappalemäärä korjattu 1 036 → 716.
6. D: hylätty. Chrome Web Store ei ota maksuja (tarkistajan lähde). Laskelma ja 5 $ -väite poistettu.
7. B:n rivi vertailutaulukossa: tarkistajan mukaan olisi pitänyt olla 4 yes, 2 unclear. Rajoite 3 muuttui (kohta 8), joten nyt 3 yes, 3 unclear.
8. Rajoite 3 yhtenäinen: kaikilla unclear, koska omistajatietoja ei ole luettu. Muutettu A:n, B:n, E:n ja F:n kohdalla "yes" → "unclear". C oli jo unclear.
9. Ranking seuraa taulukkoa: järjestys nyt ensin "no" ja sitten "yes". Kärki on B ja F (aiemmin A ja F). A on sijalla 3. Tasatilanteen ratkaisu on kirjattu erikseen ja on minun valintani (Inference).
10. "F tarvitsee vähiten myyntiä" -väite poistettu. E:n poisjäämisen syy kirjattu: yksi "no" rajoitteessa 2.
11. Payhip-maksut: 5 % ilmaisella tasolla vahvistettu hakutuloksessa. Korttimaksu 2,9 % + 0,30 $ merkitty unverified ja poistettu laskelmista. Plus (29 $/kk, 2 %) ja Pro (99 $/kk, 0 %) lisätty. Kohdat A, B, F päivitetty.
12. Rajoite 4: AI-kulu lisätty lead-oletuksena, merkitty Inference. Oletus muuttuu, jos käytetään maksullista API-avainta. Kohta on siirretty yhteisiin oletuksiin.
13. "(no Finnish source found)" lisätty puuttuviin kohtiin: Payhip, Gumroad, Paddle, Stripe, Etsy, Lemon Squeezy, KDP (hinta, AI-ilmoitus), Chrome, Info Norden (Pohjoismainen, ei viranomainen), WPS, Anthropic.
14. Lähteet 22-23 lisätty (Payhip-maksut). Lähteet 13, 15 lisätty (Chrome ja KDP tarkistajan mukaan). Lähde 12 merkitty vain kierrokselta 1.
