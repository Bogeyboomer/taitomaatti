# Tuote-5k, vaihe 1: tuotevaihtoehdot

Päivä: 2026-12-15. Tavoite: 5 000 € / kk liikevaihtoa ilman ALV:a, viimeistään 2027-06-15.

## Yhteenveto

Kuusi vaihtoehtoa. Lupaavimmat B2B-vaihtoehdot ovat 1 (BIM-mallin tarkastus suunnittelutoimistoille) ja 4 (Tekla/Revit-mallin määrälaskenta ja materiaaliluettelo), koska ne hyödyntävät perustajan piirtäjä- ja mallinnusosaamista. Vaihtoehto 1 vaatii 13-25 maksavaa asiakasta ja vaihtoehto 4 vaatii 17-34 maksavaa asiakasta hinnasta riippuen. Kuluttajavaihtoehto (5) vaatii 419-698 maksavaa tilaajaa hinnasta riippuen, joten se on kallein tavoittaa. Yksikään hinta ei ole suomalaisesta lähteestä vahvistettu (no Finnish source found). Kaikki hintaehdotukset ovat perustuvia arvioita, ja ne on merkitty "Inference:".

Laskukaava kaikille: 5 000 € / (kuukausihinta ilman ALV:a) = tarvittavien maksavien asiakkaiden määrä, pyöristettynä ylöspäin.

ALV-huomio: Procountorin hinnaston mukaan hintoihin lisätään 25,5 % ALV (lähde: Procountor-hinnasto, ks. Sources 1). Kuluttajille myytävä digitaalinen palvelu on tulkittavissa samalla verokannalla. Tämä on tulkinta, ei vahvistettu lähde (Inference).

---

## Vaihtoehto 1: BIM-mallin tarkastuspalvelu suunnittelutoimistoille (B2B, rakennesuunnittelu)

**Kuka ostaa ja mikä ongelma:** Rakennesuunnittelu- ja LVI/sähkösuunnittelutoimistot, jotka tarkistavat Tekla- tai Revit-malleja ennen luovutusta. Ongelma: käsin tehty mallitarkastus on hidasta, ja tilaajan vaatimukset vaihtelevat (unverified). Järvenpää kuvaa julkisesti prosessin: mallit tarkistetaan sääntöjoukolla ja tuloksena on PDF-raportti tai BCF-ongelmalista (Sources 14). Muiden kaupunkien sääntöjoukoista ei ole lähdettä (unverified).

**Hinta:** Inference: 200-400 EUR / kk / toimisto (tai pay-per-model). Suomalaista hinnoittelua ei löytynyt (no Finnish source found). Kansainväliset vertailukohteet: Solibrin hinnoittelusivu on olemassa, mutta euromääriä ei näkynyt hakutuloksissa (Sources 15, no Finnish source found). TÜV SÜD tarjoaa BIM-mallitarkastuksen palveluna, mutta hintaa ei ole julkaistu (Sources 16, no Finnish source found). Revizto toteaa, että BIM-palvelun hinta selviää tarjouspyynnöllä (Sources 17, no Finnish source found).

**Arithmetic:**
- 200 EUR / kk: 25 asiakasta
- 250 EUR / kk: 20 asiakasta
- 400 EUR / kk: 13 asiakasta

**Kilpailijat ja vaihtoehdot:**
- Järvenpään kaupungin oma tietomalliklinikka (julkinen prosessi, ei kaupallinen tuote) (Sources 14)
- Solibri Model Checker, hinta ei julkisesti euroissa (Sources 15, no Finnish source found)
- TÜV SÜD, kolmannen osapuolen palvelu, hinta ei julkinen (Sources 16, no Finnish source found)
- Revizto, hinta tarjouspyynnöllä (Sources 17, no Finnish source found)
- Suomalaista tuotetta tai palveluntarjoajaa ei löytynyt hakutuloksista (ks. Gaps)

**Mitä AI-agentit voivat rakentaa:** Säännöt (kuvaus tarkastuskriteereistä), raporttigeneraattori, PDF/BCF-tuotos, verkkosovelluksen runko, dokumentaatio, markkinointisisältö. Perustajan pitää tuntea Tekla/Revit-mallin rakenne ja tarkastuskriteerit (Inference). Tekla-mallin lukeminen vaatii API-osaamista ja mahdollisesti Trimblen/Autodeskin lisenssejä, ja se on kriittinen askel (Inference).

**Mitä perustaja tekee itse:** Asiakkaiden löytäminen suunnittelutoimistoista, pilottisopimus, pilottitarkastusten tekeminen ja niiden arviointi, tietoturvakysymykset.

**Rakennusaika ensimmäiseen myytävään versioon:** Inference: 2-4 kuukautta.

**Pääriski:** Tekla lisää itse AI-toimintoja. Tekla Structures 2026:ssa on esikatselutoiminto Tekla Model Assistant (Preview), joka tekee mallinnus- ja piirustustehtäviä luonnollisen kielen komennoilla. Se on saatavilla vain Diamond-, Graphite- tai Carbon-tilauksilla, ja esikatseluominaisuudet voivat muuttua tai poistua (Sources 9, 40, 41; no Finnish source found). Jos alustan oma työkalu riittää, asiakkaat eivät maksa erikseen (Inference). Revitin omista AI-toiminnoista ei ole lähdettä (unverified). Lisäksi Tekla ilmoittaa, että 1.1.2028 alkaen kaikki Tekla-ohjelmistot ovat käyttäjäkohtaisia tilauksia (Sources 19, no Finnish source found).

---

## Vaihtoehto 2: Työmaapuheesta päiväkirja ja raportti (B2B, rakennustyömaat)

**Kuka ostaa ja mikä ongelma:** Rakennusliikkeiden ja urakoitsijoiden työnjohto. Työmaapäiväkirja ja muistiot kirjataan käsin tai puhelimella, ja se on aikaa vievää (unverified). Ratkaisu: työmaalla puhutaan ääniviesti, ja tekoäly tekee siitä jäsennellyn päiväkirjan (tehdyt työt, avoimet asiat, seuraavat askeleet). Ääni-päiväkirjatyökalu on olemassa kansainvälisesti (VOMO, Benetics; no Finnish source found), ja suomalainen opinnäytetyö testasi työmaapuheen muuntamista raporteiksi käyttäen Whisper-tunnistusta ja kielimallia. Sanavirhe oli noin 5 % työmaanauhoituksissa ja 2 % toimistonauhoituksissa (Sources 20; lähdettä ei avattu, unverified).

**Hinta:** Inference: 99-149 EUR / kk / yritys. Vertailukohdat: Suomalaisen e-Kirjuri-palvelun hintaa ei näkynyt (lisäosat erillisiä) (Sources 21). Tyoaika-sovellus on ilmainen työajanseurantaan, mutta ei päiväkirjaan (Sources 22). Kansainvälisissä työajanseurantatyökaluissa on hinnoittelu käyttäjäkohtaista, esimerkiksi 3,99 USD / käyttäjä / kk (Sources 23, no Finnish source found). Tämä on ainoa suora hintatieto ja se on dollareissa, eikä se ole päiväkirjatuote.

**Arithmetic:**
- 99 EUR / kk: 51 asiakasta
- 149 EUR / kk: 34 asiakasta

**Kilpailijat ja vaihtoehdot:**
- e-Kirjuri, suomalainen työaikakirjausapu urakoitsijoille (Sources 21)
- Tyoaika, ilmainen työmaasovellus työaikakirjaukseen (Sources 22)
- VOMO, äänimuistiosta päiväkirja, kansainvälinen (hinta ei julkisesti näkynyt, Sources 24, no Finnish source found)
- Benetics, AI-ääniassistentti työmaille, Saksa/Sveitsi (ei suomalainen, hinta ei julkisesti näkynyt, Sources 25, no Finnish source found)
- Fieldwire ja muut työmaanhallintatyökalut, kansainväliset (Sources 26, no Finnish source found)
- Suomalaisia ääni-päiväkirjatuotteita ei löytynyt. RT:n startup-tapahtumassa 2026-04 esiteltiin ratkaisuja, mutta niitä ei tarkistettu (Sources 27)

**Mitä AI-agentit voivat rakentaa:** Puheentunnistus (valmis malli), jäsennyksen kielimalli, raporttipohjat, mobiili- tai web-käyttöliittymä, käyttöönotto-ohjeet. Kuuluu hyvin agenteille (Inference).

**Mitä perustaja tekee itse:** Työmaakäyttäjien haastattelu ja pilotit (vaatii työmaavierailuja), suomalaisen rakennusalan sanaston ja työmaakäytäntöjen kalibrointi, myyntipuhelut urakoitsijoille.

**Rakennusaika ensimmäiseen myytävään versioon:** Inference: 3-5 kuukautta.

**Pääriski:** Työmaan äänitystilanteet (melu, useat puhujat) ja asiakkaiden valmius maksaa uudesta työkalusta, kun vanhat tavat toimivat (unverified). Aalto-yliopiston raportin mukaan tekoälytyökalujen käyttöönotto yrityksissä on kasvanut nopeasti mutta käyttöaste on vielä kohtalainen (Sources 28; hakutuloksen tiivistelmä, unverified). Myös kilpailu kansainvälisten tuotteiden kanssa on kovaa.

---

## Vaihtoehto 3: AI-puhelinvastaaja pienille palveluyrityksille (B2B, LVI, sähkö, kiinteistöhuolto)

**Kuka ostaa ja mikä ongelma:** Pienet palveluyritykset (LVI, sähkö, siivous, kiinteistönhuolto), jotka menettävät tarjouspyyntöjä, kun puhelu ei vastata. AI vastaa, kerää tiedot ja välittää ne. Ongelma on todellinen kaikilla pienillä yrityksillä (unverified), mutta suomalaista markkinadataa ei löytynyt (ks. Gaps).

**Hinta:** Inference: 149-249 EUR / kk / yritys. Vertailukohdat: Techsy (suomenkielinen artikkeli) listaa Winnobot-palvelun hintaan 49 USD / kk tai 349 USD / vuosi, veroton (Sources 29; hinta ei ole suomalainen eikä varmistettu, unverified). Sama lähde arvioi AI-puheagentin hinnaksi noin 0,40 USD / puhelu (Teneo-data) (Sources 29, unverified). IONOS kuvaa yleisiä hinnoittelumalleja englanniksi, ei Suomen hintoja (Sources 30, no Finnish source found). Jotform tarjoaa suomenkielisen puhelinvastaajan ilmaisella aloituksella (Sources 31).

**Arithmetic:**
- 149 EUR / kk: 34 asiakasta
- 199 EUR / kk: 26 asiakasta
- 249 EUR / kk: 21 asiakasta

**Kilpailijat ja vaihtoehdot:**
- Winnobot (hinta USD, Sources 29, unverified)
- Jotform AI-agentit puhelin (ilmainen aloitus, Sources 31)
- Yleiset AI-vastauspalvelut, kuten IONOS-luettelossa mainitut (Sources 30, no Finnish source found)
- Suomalaisia kilpailijoita ei löytynyt tässä haussa (ks. Gaps)

**Mitä AI-agentit voivat rakentaa:** Käytännössä kaiken ohjelmoinnin ja asetukset. Valmis alusta voi riittää, jolloin tuote on lähinnä myyntiä ja asennusta (Inference). Suomenkielinen puhe ja alan sanasto vaativat testausta.

**Mitä perustaja tekee itse:** Myynti, asiakaskohtainen käyttöönotto, mahdollisesti puhelinnumeroiden ja tietosuojasopimusten hoito (perustajan pitää itse tehdä sopimukset, Inference).

**Rakennusaika ensimmäiseen myytävään versioon:** Inference: 1-2 kuukautta, jos käytetään valmista alustaa.

**Pääriski:** Ei ole omaa teknologiaa, ja alustojen hinnat voivat laskea. Lisäksi kilpailu on kovaa, ja kuluttajalaatu vaihtelee (unverified). Tämä vaihtoehto ei hyödynnä perustajan rakennusosaamista.

---

## Vaihtoehto 4: Tekla/Revit-mallin määrälaskenta ja materiaaliluettelo (B2B, suunnittelutoimistot ja hankintaan)

**Kuka ostaa ja mikä ongelma:** Suunnittelu- ja hankintatoimistot, jotka tarvitsevat mallista määrät, materiaaliluettelot ja hankintalistat. Nykyään tämä tehdään usein käsin Excelissä (unverified). Automaatio (lisäosa tai skripti) tuottaa listat ja vie ne Exceliin tai ERP:iin. Perustajan Tekla- ja Revit-osaaminen on tässä suora etu.

**Hinta:** Inference: 150-300 EUR / kk / toimisto. Vertailukohdat: Autodesk App Storen lisäosat näkyvät USD-hinnoin, esimerkiksi RQuick Select 2025 16 USD / kk ja BIM_SOFT_General_Package 200 USD / kk (Sources 32; hakutulos, unverified, no Finnish source found). Autodeskin AEC Collection on listattu 210 USD / kk, mutta lähde (Sources 33) on Robot Structural Analysis -sivu, joka ei vahvista tätä hintaa suoraan (unverified, no Finnish source found). Tekla-tilausten hinnat eivät ole julkisia (G2 ja Tekla-sivut ohjaavat myyntiin) (Sources 34, no Finnish source found).

**Arithmetic:**
- 150 EUR / kk: 34 asiakasta
- 300 EUR / kk: 17 asiakasta

**Kilpailijat ja vaihtoehdot:**
- Autodesk App Store -lisäosat Revitille (USD, Sources 32, unverified, no Finnish source found)
- Tekla Structuresin omat työkalut ja raportointi (hinta tilauksen mukana, Sources 34, no Finnish source found)
- Excel-pohjaiset käsin tehdyt listat (ilmainen, yleisin käytäntö, Inference; ei lähdettä, unverified)
- Suomalaisia määrälaskentatuotteita ei löytynyt tästä hausta (ks. Gaps)

**Mitä AI-agentit voivat rakentaa:** Skriptit mallin purkamiseen, raporttipohjat, Excel-viennit, testit, dokumentaatio, verkkosivu ja lisäosan kuvaus. Tekla Open API ja Revit API ovat dokumentoituja (Inference), joten agentit voivat kirjoittaa koodia niiden pohjalta.

**Mitä perustaja tekee itse:** Testaus omilla malleillaan, asiakkaiden määrittely (mitä lasketaan ja miten), myynti suunnittelutoimistoille, mahdollinen lisenssikysymys Tekla/Revit-alustoilla.

**Rakennusaika ensimmäiseen myytävään versioon:** Inference: 2-4 kuukautta (Revit-versio nopeammin, Tekla hitaammin).

**Pääriski:** Alustan oma toiminto (Tekla ja Revit) voi korvata lisäosan. Myös Tekla-lisenssimuutos vaikuttaa asiakkaiden lisenssitilanteeseen (Sources 19). Lisäksi Autodeskin ja Trimblen lisäosapolitiikka voi rajoittaa julkaisua (Inference).

---

## Vaihtoehto 5: Kuluttajan äänikumppani-tilaus (B2C, vertailuvaihtoehto)

**Kuka ostaa ja mikä ongelma:** Suomalaiset kuluttajat, jotka haluavat puhua tekoälylle päivittäin esimerkiksi yksinäisyyden, muistutusten tai päiväkirjan takia. Suomalainen Yle-juttu kuvaa kahden ihmisen tekoälyn käyttöä päivittäin, ja yksinäisyys on yksi syy (Sources 35). Juttu ei ole tilasto eikä kuvaa markkinaa. Yhdysvaltalainen ElliQ-robotti on ikääntyneille suunnattu tekoälyseuralainen. Sen pilotin tuloksen mukaan 94 % käyttäjistä koki olonsa vähemmän yksinäiseksi, mutta tulos on valmistajan ja viranomaisen raportoima (Sources 36, no Finnish source found; 94 %-luku unverified).

**Hinta:** Inference: 9-15 EUR / kk, ALV sisältyy kuluttajahintaan. Esimerkkihinta 12,90 EUR / kk on oma oletus, ei lähteestä (Inference). Suomalaista kuluttajahintaa ei löytynyt (no Finnish source found).

**Arithmetic (ALV 25,5 % Sources 1 mukaan, Inference):**
- 9 EUR / kk sisältäen ALV:n on noin 7,17 EUR ilman ALV:a, joten tarvitaan 698 tilaajaa (5 000 / 7,17).
- 12,90 EUR / kk sisältäen ALV:n on noin 10,28 EUR ilman ALV:a, joten tarvitaan 487 tilaajaa (5 000 / 10,28).
- 15 EUR / kk sisältäen ALV:n on noin 11,95 EUR ilman ALV:a, joten tarvitaan 419 tilaajaa (5 000 / 11,95).

**Kilpailijat ja vaihtoehdot:**
- Yleiset chatbotit (ilmaisia tai pienellä maksulla), hinnat ja tiedot eivät tässä haussa (Gaps)
- ElliQ, Yhdysvallat, laitehankinta, ei suomalainen (Sources 36, no Finnish source found)
- Replika ja vastaavat sovellukset: hintoja ei tarkistettu tässä haussa (unverified)

**Mitä AI-agentit voivat rakentaa:** Sovellus, puheentunnistus, puhesynteesi, keskustelulogiikka, markkinointisisältö ja sosiaalisen median sisältö. Tämä on agenttien vahvuus (Inference).

**Mitä perustaja tekee itse:** Tuotteen luonne ja turvallisuusrajat (erityisesti herkät aiheet kuten yksinäisyys), sosiaalisen median sisältö ja yhteisön rakentaminen, mahdolliset kuluttajavalitukset ja tietosuojakysymykset.

**Rakennusaika ensimmäiseen myytävään versioon:** Inference: 4-6 kuukautta.

**Pääriski:** Kuluttajat maksavat harvoin pysyvästi, ja asiakashankinta on kallista (unverified). 419-698 maksavaa tilaajaa on suuri luku ilman valmista jakelukanavaa (Inference). Lisäksi Yle-jutun lähde ei ole tilasto, ja herkät käyttötapaukset vaativat huolellista turvallisuussuunnittelua. Tämä on hitain tapa saavuttaa 5 000 EUR / kk.

---

## Vaihtoehto 6: Tekla/Revit-koulutus ja mallipohjapalvelu suunnittelutoimistoille (B2B, perustajan henkilökohtainen palvelu)

**Kuka ostaa ja mikä ongelma:** Suunnittelutoimistot ja rakennesuunnittelijat, jotka haluavat työntekijöilleen koulutusta Tekla- tai Revit-ohjelmiin ja valmiita mallipohjia tai sapluunoita. Koulutuksen ostajia ovat HR ja työnjohto (Inference). Suomalainen Tekla Campus tarjoaa koulutusta oppilaitoksille, ei yrityksille (Sources 37). Yritysten koulutuksen markkinaa ei tutkittu tässä haussa (ks. Gaps).

**Hinta:** Inference: 800-1 200 EUR / koulutuspäivä / ryhmä. Vertailukohta: yhden suomalaisen konsulttiyrityksen profiilissa päiväkustannus on 800-1 200 EUR, mutta se koskee konsultteja eikä koulutusta (Sources 38). Tekla-koulutuksen hinta ei ollut julkisesti näkyvissä (Gaps).

**Arithmetic:**
- 1 000 EUR / koulutuspäivä: 5 koulutuspäivää kuussa tuottaa 5 000 EUR. Tämä vaatii noin viisi täyttä päivää kuukaudessa perustajalta, joten tämä ei skaalaudu ilman kouluttajia (Inference).
- Jos mallipohja on tuote (oletus, esim. 300 EUR / toimisto / kk), tarvitaan 17 asiakasta (Inference).

**Kilpailijat ja vaihtoehdot:**
- Tekla Campus ja Trimblen virallinen koulutus (Sources 37)
- Yksityiset Tekla- ja Revit-kouluttajat Suomessa (ei löydetty tässä haussa, Gaps)
- Tilaajan sisäiset oppaat (Inference)

**Mitä AI-agentit voivat rakentaa:** Koulutusmateriaali, kysymyspankit, mallipohjat, verkkokurssin rakenne, markkinointi. Kurssin toteutus ja arviointi vaativat ihmistä (Inference).

**Mitä perustaja tekee itse:** Koulutuspäivät, asiakasyhteydet, hinnoittelu, myynti, asiakkaiden luottamus.

**Rakennusaika ensimmäiseen myytävään versioon:** Inference: 1-2 kuukautta (koulutusmateriaali), myynti jatkuvaa.

**Pääriski:** Sidottu perustajan aikaan, joten tulot eivät kasva tuotteena (Inference). Lisäksi Tekla- ja Revit-koulutuksen kysyntä on tuntematon (Gaps). Tekla-lisenssimuutos (Sources 19) voi muuttaa koulutustarvetta.

---

## Taulukko vertailuun

| # | Vaihtoehto | Asiakas | Arvio hinta / kk (Inference) | Asiakkaita 5 000 EUR | Rakennusaika (Inference) | Pääriski |
|---|---|---|---|---|---|---|
| 1 | BIM-mallin tarkastus | Suunnittelutoimisto | 200-400 EUR | 13-25 | 2-4 kk | Alustan oma AI |
| 2 | Työmaapuhe-päiväkirja | Urakoitsija | 99-149 EUR | 34-51 | 3-5 kk | Kilpailu, käyttöönotto |
| 3 | AI-puhelinvastaaja | Pieni palveluyritys | 149-249 EUR | 21-34 | 1-2 kk | Ei omaa teknologiaa |
| 4 | Tekla/Revit määrälaskenta | Suunnittelu/hankinta | 150-300 EUR | 17-34 | 2-4 kk | Alustan oma toiminto |
| 5 | Kuluttajan äänikumppani | Kuluttaja (B2C) | 9-15 EUR (sis. ALV) | 419-698 | 4-6 kk | Asiakashankinta |
| 6 | Tekla/Revit koulutus | Suunnittelutoimisto | 800-1 200 EUR / päivä | 5 päivää / kk | 1-2 kk | Sidottu perustajan aikaan |

Inference: Vaihtoehto 1 ja 4 ovat lähimpänä perustajan osaamista. Vaihtoehto 2 on suurin markkina mutta vaatii työmaakäyttäjien pilotteja. Vaihtoehto 3 on nopein toteuttaa mutta ei hyödynnä perustajan rakennusosaamista. Vaihtoehto 5 on vertailun vuoksi kallein tavoittaa. Vaihtoehto 6 on nopein rahana mutta ei skaalaudu.

Inference: Kuuden kuukauden aikataulu (2026-12-15 -> 2027-06-15) on lyhyt. Ensimmäisen maksavan asiakkaan tulisi olla mukana noin helmikuuhun 2027 mennessä, jotta 5 000 EUR / kk on mahdollinen kesäkuuhun mennessä. Tämä on yhteensopiva vaihtoehtojen 1, 3 ja 4 kanssa, ei 5:n kanssa.

---

## Sources

1. Procountor Taloushallinto -hinnasto 01.03.2026 (ALV 25,5 %, API-maksut), https://procountor.fi/wp-content/uploads/2026/01/Procountor_Taloushallinto_Hinnasto_01-03-2026.pdf (accessed 2026-12-15)
2. Procountor Solo -hinnat (Solo 11,90 / 23,90 / 31,90 EUR ennen ALV:a, liukuva 12 kk liikevaihto, sivun englanninkielinen versio), https://procountor.fi/en/procountor-solo/prices/ (accessed 2026-12-15)
3. Tekla, Lisenssityypin muutos: Standard-, Flex- ja Worldwide-lisenssien myynnin päättyminen (suomenkielinen tukiartikkeli; koskee myynnin päättymistä, ei yksinään vuoden 2028 muutosta), https://support.tekla.com/fi/article/change-of-license-type-end-of-sale-of-standard-flex-and-worldwide-licenses (accessed 2026-12-15)
4. Procountor Taloushallinto -hinnasto (sama kuin 1, ALV-kohta)
5. Tilastokeskus, Yritysten rakenne- ja tilinpäätöstilasto 2024 (607 660 yritystä, ei toimialakohtaista erittelyä suunnittelupalveluille), https://stat.fi/fi/julkaisu/cm17idn2a7kpv07vxcwwh4dc7 (accessed 2026-12-15) (lukumäärä ei varmistunut, unverified)
6. Duunitori, tekninen piirtäjä -työpaikat (yksi ilmoitus 3 500-4 500 EUR / kk palkka, ei tuntihinta), https://duunitori.fi/tyopaikat/ammatti/tekninen-piirtaja (accessed 2026-12-15)
7. Consultport, Accountor Suomi -profiili (päivähinta 800-1 200 EUR, konsultit, ei piirtäjät), https://consultport.com/consultancy-finder/profile/?id=53384 (accessed 2026-12-15)
8. Canva Suomi -hinnoittelusivu (Canva Pro vuosihinta 110 EUR, kuukausihinta ei varmistettu), https://www.canva.com/fi_fi/pricing/ (accessed 2026-12-15)
9. Tekla Structures 2026 -julkaisu, AI-ominaisuudet esikatselussa (Trimble), https://news.trimble.com/Trimble-Unveils-2026-Tekla-Software-Accelerating-BIM-Engineering-and-Construction-Productivity-Through-Streamlined-Workflows-and-AI?asPDF=1 (accessed 2026-12-15) (englanninkielinen, ei suomalainen lähde; ei sisällä tuotenimeä Tekla Model Assistant (Preview), ks. Sources 40)
10. Tekla Structures -hinnoittelu G2 (ei julkista hintaa), https://www.g2.com/products/tekla-structures/pricing (accessed 2026-12-15) (kansainvälinen)
11. Tekla Campus oppilaitoksille (Suomi), https://www.tekla.com/fi/ratkaisut/tekla-campus/oppilaitokset (accessed 2026-12-15)
12. Yle, tekoälyn kanssa asuminen (haastattelut, yksinäisyys) https://yle.fi/a/74-20207229 (accessed 2026-12-15)
13. Techsy, suomenkielinen opas AI-ääniagentti puhelinkeskusautomaatio (Winnobot 49 USD / kk, 349 USD / vuosi; Teneo 0,40 USD / puhelu), https://techsy.io/fi/blog/ai-aaniagentti-puhelinkeskusautomaatio (accessed 2026-12-15) (lukuja ei varmistettu, unverified)
14. Järvenpään kaupunki, tietomalliklinikka 5, tietomallin tarkastus Solibrilla (suomi), https://jarvenpaa.fi/files/a8cb939290d3a93efe1611904a373566d252972a/tietomalliklinikka-5-tietomallin-tarkastus-solibrissa-fin.pdf (accessed 2026-12-15)
15. Solibri, hinnoittelusivu (paketit, ei euromääriä hakutuloksessa), https://www.solibri.com/pricing (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
16. TÜV SÜD, BIM-mallitarkastus (ei hintaa), https://www.tuvsud.com/en-gb/industries/real-estate/bim-and-digital-services/bim-model-check (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
17. Revizto, BIM-kustannukset (hinta tarjouksen mukaan), https://revizto.com/en/bim-cost-price/ (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
18. Tekla Structures 2026 release notes, suomenkielinen sivu (AI-ominaisuudet, ei avattu täysin), https://support.tekla.com/fi/doc/tekla-structures/2026/rel_cover (accessed 2026-12-15)
19. Tekla, End of life -sivu (kaikki Tekla-ohjelmistot Named User -tilauksina 1.1.2028 alkaen; hakutuloksen teksti, sivua ei avattu kokonaan), https://www.tekla.com/products/end-of-life (accessed 2026-12-15) (englanninkielinen, kansainvälinen, no Finnish source found)
20. Ala-Mutka, Metropolia-opinnäytetyö, työmaapuhe raporteiksi (Whisper, sanavirhe noin 5 % työmaa / 2 % toimisto), https://theseus.fi/bitstream/handle/10024/819434/Ala-Mutka_Jukka.pdf?sequence=2 (accessed 2026-12-15) (lukuja ei varmistettu, unverified)
21. e-Kirjuri, getapp-listaus (suomalainen työaikakirjausapu, hinta ei näkyvissä), https://www.getapp.com/all-software/a/e-kirjuri/ (accessed 2026-12-15)
22. Tyoaika-sovellus, App Store (ilmainen, vaatii paikannuspalvelu.fi-tunnukset), https://apps.apple.com/lc/app/tyoaika/id1482297884 (accessed 2026-12-15)
23. Kansainvälinen työajanseuranta, hintatiedot getapp / workmax (USD), https://www.getapp.com/hr-employee-management-software/a/day-work-book (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
24. VOMO, työmaan äänitteet päiväkirjaksi (suomenkielinen sivu, hinta ei näkyvissä), https://vomo.ai/fi/use-case/contractors (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
25. Benetics, AI-ääniassistentti työmaille (Equipment World), https://www.equipmentworld.com/technology/article/15750574/ai-voice-assistant-transforms-construction-jobsite-tasks (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
26. Fieldwire, työmaanhallinnan hinnoittelu (USD), https://www.fieldwire.com/blog/construction-management-software-pricing/ (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
27. RT, startup-tapahtuma rakennusalan haasteisiin 2026-04, https://rt.fi/en/tiedotteet-ja-uutiset/2026/04/startupit-esittelivat-ratkaisujaan-rakennusalan-arkipaivan-haasteisiin/ (accessed 2026-12-15)
28. Aalto-yliopisto, B2030 tekoäly loppuraportti 2025, https://www.aalto.fi/sites/default/files/2025-12/B2030-tekoaly-loppuraportti_2025.pdf (accessed 2026-12-15) (hakutuloksen tiivistelmä, ei avattu kokonaan, unverified)
29. Techsy, sama kuin 13
30. IONOS, AI answering service cost (hinnoittelumallit, englanniksi), https://www.ionos.com/digitalguide/e-mail/technical-matters/ai-answering-service-cost/ (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
31. Jotform, AI-agentit puhelin (suomi, ilmainen aloitus), https://www.jotform.com/fi/ai/agents/channels/phone/ (accessed 2026-12-15)
32. Autodesk App Store, Revit-lisäosat (USD-hinnat hakutuloksen mukaan), https://apps.autodesk.com/RVT/en/Home (accessed 2026-12-15) (kansainvälinen, no Finnish source found, hinnat unverified)
33. Autodesk, Robot Structural Analysis -sivu (hakutuloksen tiivistelmässä mainittu AEC Collection 210 USD / kk; sivu ei tue väitettä suoraan), https://www.autodesk.com/fi/products/robot-structural-analysis/overview (accessed 2026-12-15) (kansainvälinen, no Finnish source found, unverified)
34. G2, Tekla Structures pricing (sama kuin 10)
35. Yle, sama kuin 12
36. AP / Fortune, ElliQ ja tekoälyseuralaiset ikäihmisille (94 % pilotti), https://fortune.com/well/2025/05/31/ai-promise-older-adults-loneliness/ (accessed 2026-12-15) (kansainvälinen, no Finnish source found, valmistajan ja viranomaisen raportoima tulos, 94 %-luku unverified)
37. Tekla Campus, Suomi (oppilaitokset), sama kuin 11
38. Consultport, sama kuin 7
39. Make a BIM, Aalto Startup Centre (tekoälymallinnus, korjausrakentaminen, ei suoraan rakennesuunnittelu), https://startupcenter.aalto.fi/meet-our-startup-make-a-bim-revolutionizes-building-information-modeling-with-ai (accessed 2026-12-15)
40. Tekla, Tekla Model Assistant (Preview) -ohje, Tekla Structures 2026 (englanninkielinen; käyttö vain Diamond-, Graphite- ja Carbon-tilauksilla; esikatselun tiedot hakutuloksesta), https://support.tekla.com/doc/tekla-structures/2026/mod_tekla_model_assistant (accessed 2026-12-15) (kansainvälinen, no Finnish source found)
41. Tekla, Preview-ominaisuudet lisenssin mukaan (esikatseluominaisuudet voivat tulla virallisiksi tai poistua; saksankielinen sivu hakutuloksesta), https://support.tekla.com/de/doc/tekla-structures/not-version-specific/preview_features_by_license (accessed 2026-12-15) (kansainvälinen, no Finnish source found)

## Gaps

- Suomalaisia hintoja ei löytynyt yhdellekään vaihtoehdolle (1, 2, 3, 4, 5, 6). Kaikki hintaehdotukset ovat Inference-arvioita, jotka perustuvat kansainvälisiin tai ei-vastaaviin lähteisiin.
- Suomalaisia kilpailijoita ei löytynyt tekoälypuhelinvastaajille, työmaäänipäiväkirjoille, Tekla/Revit-määrälaskennalle eikä BIM-tarkastukselle, paitsi e-Kirjuri (hinta puuttuu) ja Järvenpään julkinen prosessi (ei kaupallinen). Hakua ei tehty tarkemmin kohdennetuilla suomenkielisillä hakusanoilla kuten "LVI-yritys tarjouspyyntö puhelin" tai "määrälaskenta Tekla Excel palvelu".
- Tekla Structuresin, Revitin ja Solibrin euromääräiset hinnat puuttuvat. Tekla-hinnoittelu on myyntiohjautuvaa.
- Suomen rakennesuunnittelu- ja arkkitehtitoimistojen lukumäärä (TOL 71) ei löytynyt. Tilastokeskuksen 607 660 yritystä on kaikkien toimialojen yhteensä (Sources 5), eikä sen lukumäärääkään ole varmistettu (unverified).
- Tekla-koulutuksen markkinahinta yrityksille ei löytynyt (Tekla Campus koskee oppilaitoksia).
- Suomalainen kuluttajamarkkina tekoälyseuralaisille: ei tilastoa eikä kilpailijahintoja.
- Canva Pro kuukausihinta Suomessa ei varmistunut (vain vuosihinta 110 EUR, Sources 8). Tämä vaihtoehto ei käytä Canvaa suoraan, joten se on vain taustatieto.
- Lisenssikysymys Tekla- ja Revit-lisäosien julkaisusta ja Autodeskin/Trimblen kumppanuusehdoista on tarkistamatta. Ei ole tietoa, saako kolmas osapuoli julkaista lisäosaa kaupallisesti ilman kumppanuutta.
- Tilastokeskuksen toimialakohtainen data piirtäjä- ja suunnittelupalvelujen kysynnästä ei ole tarkistettu.
- Yksikään lähde ei kerro, mikä on suomalaisten rakennusalan yritysten valmius maksaa tekoälytyökaluista. Aalto-raportti kuvaa käyttöönoton olevan kohtalaista (Sources 28), mutta ei hintatietoja.
- Tämä tiedosto ei sisällä myyntitietoja, asiakashaastatteluja tai kilpailija-analyysiä, joita tarvitaan ennen päätöstä.
- Autodesk AEC Collection -hinta (210 USD / kk) ja Revit-lisäosien hinnat eivät ole varmistettuja (unverified).
- Tekla Model Assistant (Preview) -tiedot perustuvat hakutuloksiin (Sources 40, 41), sivuja ei avattu kokonaan. Revitin AI-toiminnoista ei löytynyt lähdettä.
- Metropolia-opinnäytetyön sanavirhelukuja, Techsy-hintoja (Winnobot, Teneo) ja ElliQ-pilotin 94 %-lukua ei ole varmistettu lähteestä (unverified).

## Korjaukset kierros 2

- Yhteenveto: vaihtoehtojen 1 ja 4 asiakasmäärät korjattu niin, että ne vastaavat laskelmia (1: 13-25, 4: 17-34). Poistettiin lause, jonka mukaan suomalaisia hintoja löytyi joillekin kohteille.
- Vaihtoehto 1: hinta-arvot ja laskelmat yhtenevät (200 EUR = 25, 250 EUR = 20, 400 EUR = 13). Taulukon rivi korjattu 13-25. Tekla-AI-riski päivitettiin: oikea nimi Tekla Model Assistant (Preview), lähteet 40 ja 41, käyttörajaus ja esikatseluriski. Lisenssimuutos linkitetty tekla.com/products/end-of-life -sivuun (Sources 19).
- Vaihtoehto 2 ja 3: lisätty puuttuva rivi 249 EUR = 21 asiakasta vaihtoehdon 3 laskelmaan (yhtenevä taulukon 21-34 kanssa).
- Vaihtoehto 4: lisätty (unverified) Excel-väitteeseen. Autodesk AEC Collection -hinnan lähde merkitty ristiriitaiseksi (Sources 33 on Robot-sivu).
- Vaihtoehto 5: taulukko ja yhteenveto korjattu 9-15 EUR (sis. ALV) -> 419-698 tilaajaa. Laskelmat tehty ALV 25,5 % jaolla (Sources 1, Inference). 12,90 EUR merkitty esimerkkihinnaksi, ei lähteeksi. "Noin 490" poistettu. Pääriskin väite merkitty (unverified).
- Kansainväliset lähteet: "(no Finnish source found)" lisätty kaikille riville, joissa on Solibri, TÜV SÜD, Revizto, VOMO, Benetics, Fieldwire, IONOS, Autodesk App Store, AEC Collection, G2, ElliQ/Fortune ja Tekla AI.
- Unverified-merkinnät lisätty: kaupunkisäännöt (Muiden kaupunkien osalta), "käsin Excelissä", "harvoin pysyvästi", Metropolia-luvut, Techsy/Teneo-luvut, ElliQ 94 %, Tilastokeskuksen 607 660 (Sources 5), Autodesk-hinnat.
- Sources: lisätty 40 ja 41 (Tekla-ohjeet), Sources 3 kuvaus korjattu (ei enää väitä 2028-muutosta), Sources 19 vaihdettu tekla.com/products/end-of-life -sivuun.
- Ei muutettu: vaihtoehto 2 ja 6 laskelmat (tarkistettu, oikein), taulukon muut rivit, ALV-huomio.
