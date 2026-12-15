# Tuote-5k, vaihe 1c, askel 2: käytännöt kahdelle kärkiehdokkaalle

Päivä: 2026-12-15. Kärki (ks. /home/user/taitomaatti/work/tuote-5k/1c-vaihtoehdot.md, kierros 2): B, vuosikalenteri (PDF), ja F, avoimen datan CSV-paketti. Tämä kierros: 9 verkkohakua (budjetti 12), 0 EUR.
Ei ratkennut tästä ympäristöstä: help.payhip.com, stat.fi, finlex.fi, developer.chrome.com ja kdp.amazon.com. Niiden väitteet ovat hakutulosten tiivistelmiä ja on merkitty niin.

## Lyhyesti

- Myyntialusta: Payhip Free Forever ei veloita kuukausimaksua (hakutulos). Se ottaa 5 % per myynti. Payhip sanoo hoitavansa EU:n digitaalisen ALV:n, mutta kolmannen osapuolen arvioiden mukaan se ei ole täysi merchant of record. Yhteydenottolomaketta tai kuittiviestin sähköpostia ei löytynyt poistettavaksi, joten ostajaviestit jäävät omistajalle. Hyvitykset ratkaisee myyjä. Omistajan tietojen näkyvyydestä ei löytynyt tietoa.
- Peruuttamisoikeus: digitaalisen sisällön peruuttamisoikeus päättyy toimituksen alkaessa vain, jos ostaja suostuu nimenomaisesti ja hyväksyy menetyksen, ja myyjä vahvistaa sen (1b-kaytannot.md kohta 5).
- Kalenteri (B): 2027 pyhät löytyvät hakutulosten lähteistä. 2028 osittain. Viranomaisen listaa ei löytynyt.
- Data (F): Tilastokeskuksen avoin data on CC BY 4.0 -lisenssin alainen, lähde on mainittava, ja muiden tuottamat aineistot kulkevat omilla ehdoillaan.
- Kanavat: yksikään kanava ei ole mitattu. Ei liikenne- eikä konversioarvoja.
- Testi: 4 viikon myynti ulkopuolisille ostajille, mittarina maksetut myynnit. Jatko- ja lopetusraja on omistajan päätös (ks. kohta 5).

## 1. Myyntialusta: Payhip Free Forever

Hinnasto:
- Free Forever: 0 $ / kk, 5 % per myynti. Plus: 29 $ / kk, 2 %. Pro: 99 $ / kk, 0 %. Prosessorin maksut (PayPal, Stripe) erikseen. Lähteet: Payhipin ohje "What are the fees" (https://help.payhip.com/article/102-what-are-the-fees , hakutulos) ja Sellfy-blogi (https://sellfy.com/blog/payhip-pricing/ , kilpailijan blogi, hakutulos). Vahvistettu: 5 % ilmaisella tasolla ja tasojen hinnat hakutuloksissa. Kortin kolmannen osapuolen väite 2,9 % + 0,30 $ ei vahvistunut (unverified). (no Finnish source found)

Myyntiverot:
- Kysymys: onko Payhip merchant of record EU:n kuluttajamyynnille?
- Payhipin oma sivu: "We assume full responsibility for collecting, reporting and paying these taxes so you don't have to." Kyse on digitaalisesta EU/UK-ALV:sta. Payhip raportoi ja maksaa kerätyt summat neljännesvuosittain (https://payhip.com/eu-vat ja https://payhip.com/features/vat-taxes , hakutulokset, ei avattu). (no Finnish source found)
- Kolmannen osapuolen arviot (https://fungies.io/payhip-review-2026 ja https://dodopayments.com/blogs/payhip-review , hakutulokset, ei avattu) sanovat, että Payhip ei ole täysi merchant of record. Myyjä vastaa muusta kuin EU/UK-digital-ALV:sta. Arviot ovat kilpailijoiden tai kolmansien osapuolien tekstejä.
- Inference: Payhipin hoito ei poista tarvetta tarkistaa Suomen ALV-ilmoitukset ja 10 000 € OSS-raja (ks. 1c-vaihtoehdot.md ja 1b-kaytannot.md kohta 1). Kirjanpitäjän tarkistus on tarpeen.
- Sivuhuomio: Payhipin ohjeen mukaan Payhip hoitaa USA:n myyntiveron 1.7.2026 alkaen (https://help.payhip.com/article/392-us-sales-tax , hakutulos). Kaksi kolmannen osapuolen arviota sanoo päinvastoin. Ei vaikuta B:hen tai F:ään, koska niiden myynti on suunnattu Suomeen ja EU:hun.

Ostajaviestit:
- Yhteydenottolomake: viestit menevät tilin sähköpostiin tai erikseen asetettuun tukiosoitteeseen. Kentät ovat kiinteät. Otsikon ja tekstin voi muokata Store Builderissa. Lomakkeen voi upottaa omana vain mukautetulla domainilla (https://help.payhip.com/article/356-contact-form , hakutulos).
- Kuittiviestin alareunassa lukee "Have any questions? Please contact [email address]". Ostajalle näkyy siis aina myyjän sähköpostiosoite (https://help.payhip.com/article/120-how-to-contact-the-seller , hakutulos).
- Yhteydenoton poistamista ei löytynyt. Staattinen FAQ onnistuu Store Builderin FAQ-osiolla (hakutulos).
- Inference: FAQ ei poista sähköpostikanavaa, joten rajoite 2 ei ole "yes". Viestit pitää joko lukea ja vastata itse tai ohjata agentille, jonka pitää pysyä ilman asiakasyhteyttä. Tämä on ristiriidassa rajoitteen 2 kanssa, ellei ostajan kysymyksiä saa tulemaan.
- Gap: agenttien automatisointi ostajaviesteissä ei ole tutkittu.

Hyvitykset:
- Payhip ei käsittele hyvityksiä. Hyvitys on myyjän ja ostajan välinen asia (https://help.payhip.com/article/281-refund-request , hakutulos).
- Chargeback-suojan saa, kun ostaja hyväksyy kaupan hyvityskäytännön ennen ostoa (https://help.payhip.com/article/287-protect-yourself-against-chargebacks , hakutulos).
- Kaupan oma käytäntö voi kieltää hyvityksen, jos tuote on ladattu. Suomen kuluttajansuojasääntely voi kuitenkin ohittaa tämän, ks. kohta 2 (Inference).
- Inference: jokainen hyvityspyyntö on omistajan päätös, joten se kuuluu rajoitteeseen 6 (hyväksynnät).

Käyttöehdot ja agentit:
- Payhipin myyntisivut "Sell AI Agents Online" (https://payhip.com/sell-ai-agents) ja "Sell AI Automation" (https://payhip.com/sell-ai-automation) kertovat, että AI-agentteja ja AI-automaatioita voi myydä, kun lait (immateriaalioikeus, tietosuoja, lisenssit) täyttyvät. Hakutulokset, ei avattu. (no Finnish source found)
- Payhipin kiellettyjen tuotteiden ohje (https://help.payhip.com/article/205-what-products-are-not-allowed-on-payhip , hakutulos) ei mainitse tekoälyä.
- Koko käyttöehtoja ei luettu. Mitään tekstiä, joka kieltäisi agentin ylläpitämän kaupan (esim. agentti vastaa ostajille tai käsittelee hyvityksiä), ei löytynyt. Tämä ei ole sama asia kuin lupa. Ennen julkaisua käyttöehdot pitää lukea tai kysyä Payhipin tuesta kirjallisesti. Tuen osoite on help-artikkelin mukaan contact@payhip.com (hakutulos). Tätä ei ole käytetty, eikä yhteydenottoa ole tehty.

Omistajan tiedot ostajalle:
- Payhipin ohjeista ei löytynyt tietoa siitä, mitä myyjätietoja kauppa näyttää ostajalle (nimi, osoite, Y-tunnus). Hakutulokset eivät käsitelleet Payhipin kuitin osoitekenttiä. (unverified, Gap)
- Ostajalle näkyy vähintään myyjän sähköpostiosoite kuitissa (ks. yllä).
- Gap: EU-kuluttajalle annettavat ennen sopimusta annettavat tiedot (kuluttajansuojalaki) eivät ole tarkistettuja (ks. 1b-kaytannot.md kohta 5).

Yhteenveto Payhipistä: alusta on vahvistettu hinnaltaan ja sen EU-ALV-väite on löydetty. Ostajaviestit, hyvitykset ja omistajatiedot jäävät osin auki, ja agenttien käyttöä koskevat ehdot on luettava itse.

## 2. Peruuttamisoikeus digitaaliselle sisällölle

Tämä on lainattu kohdasta 5 tiedostossa /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md (lähteet siellä: Minilex https://www.minilex.fi/node/107319 , KKV-webinaari https://www.kkv.fi/uploads/sites/2/kuluttajansuojalain-uusi-5-a-luku_webinaari_13092022.pdf , Edilex-uutinen https://www.edilex.fi/uutiset/96542 , kaikki hakutuloksia). Tässä kierroksella en avannut lähteitä uudelleen, koska stat.fi ja finlex.fi eivät ratkeneet. Myös Minilex on hakutulos.

- Peruuttamisaika on 14 päivää sopimuksesta. Digitaalisen sisällön ja sähköisesti toimitettavien palvelujen osalta aika lasketaan sopimuksentekohetkestä (1b-kaytannot.md kohta 5).
- Peruuttamisoikeus voi lakata sähköisen toimituksen alettua vain, jos kuluttaja on nimenomaisesti suostunut toimitukseen ja hyväksynyt oikeuden menetyksen, ja myyjä on vahvistanut sen. Ilman näitä oikeus säilyy. Kuluttaja voi peruuttaa eikä maksa jo toimitetusta sisällöstä (1b-kaytannot.md kohta 5; viitteet kuluttajansuojalain 6 luku 14, 16 ja 24 §, hakutulos).
- Mitä myyjän pitää tehdä, jotta oikeus päättyy toimitukseen (Inference, 1b-kaytannot.md kohdan käytännön muotoilu):
  1. Ennen ostoa kaksi erillistä rastia: (a) suostumus siihen, että toimitus alkaa heti, ja (b) hyväksyntä siihen, että peruuttamisoikeus päättyy toimituksen alkaessa.
  2. Ostajalle lähetettävä vahvistusviesti, jossa molemmat kohdat todetaan, ja toimitus vasta sen jälkeen.
- Payhipissä ei löytynyt ohjetta kahdelle mukautetulle rastille eikä vahvistusviestin muokkaukseen (unverified, Gap). Tämä on tarkistettava ennen julkaisua.
- Ennen sopimusta annettavat tiedot ja peruuttamisohjeen malli eivät ole lukemia (Gap, 1b-kaytannot.md).

## 3. Tuotekohtaiset tiedot

### 3a. B: vuosikalenteri (PDF), vuodet 2027 ja 2028

Virallinen lähde: ei löytynyt. Finlex ja valtioneuvoston sivut eivät ratkenneet tästä ympäristöstä. Tämä on tärkein puute tässä osiossa (Gap).

Hakutulokset:
- 2027, STT-tiedote "Vuonna 2027 saadaan kahdeksan arkivapaapäivää" (https://www.sttinfo.fi/tiedote/72486654/vuonna-2027-saadaan-kahdeksan-arkivapaapaivaa , hakutulos): pitkäperjantai 26.3., pääsiäispäivä 28.3., toinen pääsiäispäivä 29.3., vappu la 1.5., itsenäisyyspäivä ma 6.12. Uudenvuodenpäivä pe 1.1., loppiainen ke 6.1., pyhäinpäivä la 6.11., joulupäivä la 25.12. (sama tiedote; viikonpäivät hakutuloksesta).
- 2028, pääsiäinen: pitkäperjantai 14.4., pääsiäispäivä 16.4., toinen pääsiäispäivä 17.4. (hakutulos, https://publicholidays.fi/?p=90 ja https://www.wincalendar.com/Suomi/kalenteri/huhtikuu-2028 ; sivuja ei avattu, vain hakutulosten tiivistelmät).
- Uudenvuodenpäivä 2028 on la (hakutulos, sama kuin laskelma). Tämä ei ole varmennettu viranomaislähteellä.

Laskelmat (Inference, ei lähdettä, kannattaa tarkistaa virallisesta almanakasta ennen julkaisua):
- Helatorstai: pääsiäispäivä + 39 pv. 2027: 6.5. (to). 2028: 25.5. (to).
- Helluntai: pääsiäispäivä + 49 pv. 2027: 16.5. (su). 2028: 4.6. (su).
- Pyhäinpäivä 2028: lauantai 4.11. (laskelma, lauantai 31.10.-6.11.).
- Juhannuspäivä (lauantai 20.-26.6.): 2027: 26.6. (la). 2028: 24.6. (la).
- Itsenäisyyspäivä 2028: 6.12. (ke, laskelma).

Liputuspäivät:
- Hakutuloksen tiivistelmän mukaan liputuspäivät on lueteltu asetuksessa 1259/2025, voimassa 1.1.2026 (https://www.finlex.fi/api/media/statute/898256/mainPdf/main.pdf , hakutulos, ei avattu). Asetusnumeroa ja voimaantuloa ei ole tarkistettu. (unverified)
- Tiivistelmän mukaan asetuksessa mainitaan seitsemän virallista liputuspäivää: Kalevalan päivä 28.2., vappu 1.5., äitienpäivä, Puolustusvoimien lippujuhla 4.6., juhannuksen liputuspäivä, isänpäivä, itsenäisyyspäivä 6.12. (unverified)
- Kiinteät päivät (28.2., 1.5., 4.6., 6.12.): 2027 ja 2028 päivämäärät ovat samat. Viikonpäivät: 28.2.2027 su, 1.5.2027 la, 4.6.2027 pe, 6.12.2027 ma; 28.2.2028 ma, 1.5.2028 ma, 4.6.2028 su, 6.12.2028 ke (laskelma).
- Äitienpäivä (toinen sunnuntai toukokuussa): 9.5.2027 ja 14.5.2028 (Inference, laskelma).
- Isänpäivä (toinen sunnuntai marraskuussa): 14.11.2027 ja 12.11.2028 (Inference, laskelma).
- Juhannuksen liputuspäivä: ks. juhannus yllä (Inference).
- Hakutuloksen mukaan on myös tavanomaisia liputuspäiviä, joita ei ole asetuksessa. Lista on Helsingin yliopiston almanakassa (https://almanakka.helsinki.fi/en/flag-days-and-holidays/flag-days-in-finland/ , hakutulos). (no Finnish source found)

Tuotteessa käytettävä taulukko: pyhät 2027 (kohdat yllä) ja 2028 (osittain). Ennen julkaisua lista pitää tarkistaa Finlexin tekstistä ja virallisesta pyhäpäivälähteestä. Tätä ei ole tehty.

### 3b. F: avoimen datan CSV-paketti

Lisenssi (Tilastokeskus):
- Tilastokeskuksen avoimeen dataan sovelletaan CC BY 4.0 -lisenssiä. Dataa voi käyttää vapaasti kaikin tavoin, kun lähde mainitaan (https://stat.fi/fi/tietoa-meista/tutustu-tilastokeskukseen/lainsaadanto/kayttoehdot , hakutulos, ei avattu; https://stat.fi/copyright , hakutulos).
- Tilastokeskuksen oma uutinen 11.1.2018: avoimen datan lisenssiksi CC BY 4.0 (https://stat.fi/uutinen/statistics-finlands-open-data-follows-the-creative-commons-attribution-40-licence , hakutulos).
- Vähimmäisviittaus: "Tilastokeskus" tai "Lähde: Tilastokeskus" (stat.fi, hakutulos). Vanhemmassa käyttöehtoasiakirjassa (2018, https://mirrors.nic.funet.fi/index/geodata/ehdot/Tilastokeskus_terms_of_use_2018.pdf , hakutulos, vanha) vaadittiin myös lisenssimerkintä ja linkki lisenssiin. Ajantasainen teksti on stat.fi/copyright-sivulla, jota ei avattu.
- Englanninkielinen esimerkki Tilastokeskukselta: "The data were downloaded from Statistics Finland's interface service on [päivämäärä] with licence CC BY 4.0." (https://stat.fi/org/lainsaadanto/copyright_en.html , hakutulos).
- Jokaisella tilastolla on oma viittausohje sivullaan (stat.fi, hakutulos).
- Rajoitus: lisenssi ei kata kaikkea sivustolla olevaa sisältöä. Muiden tuottamiin aineistoihin sovelletaan niiden omia käyttöehtoja. Toimeksiantona tuotettujen aineistojen ehdot määräytyvät sopimuksin (stat.fi, hakutulos).

Ehdotettu lähdeteksti (Inference, perustuu yllä olevaan):
"Lähde: Tilastokeskus, [taulukon nimi], [päivämäärä], CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Aineistoa on muokattu: [mitä muutettiin]."
- Lisenssilinkki on CC:n yleinen osoite, jota ei ole tarkistettu tässä kierroksessa (unverified).
- Muutosmerkintä on CC BY 4.0 -lisenssin yleinen vaatimus. Tätä ei ole haettu tässä kierroksessa (Inference).

Mitä ei ole tarkistettu:
- Mikä tilasto tai taulukko on lähde. Kuntien perustiedoilla voi olla eri tuottaja. Jos tuottaja on muu kuin Tilastokeskus, sen ehdot pätevät (Gap).
- Stat.fi:n nykyinen käyttöehto ei avautunut tässä ympäristössä (Gap).

Myyntiarvo (Inference): data on ilmaista Tilastokeskuksesta. Myytävä arvo on siivous, skeema ja muutosloki. Tämä on huomattava myyntiperustelussa.

### 3c. Ei kuulu kärkeen

Google Sheets -malli (A) ei ole kärjessä, joten sen Sheets-jakelu ja Googlen ehdot on jätetty pois tästä kierroksesta.

## 4. Ostajat ilman maksettua mainontaa

| Kanava | Mitä tiedetään | Inference |
|---|---|---|
| Payhipin oma kauppa ja hakutoiminto | Payhipissä on kauppasivut, mutta Payhipin oman haun tai markkinapaikan toimintaa ei vahvistettu. (Gap) | Kauppasivu toimii linkkinä, ei varmaa löytöväylää. |
| Google-haku suomeksi | Hakusanamääriä ei mitattu. Tilastokeskuksen data on ilmaista muualla, mikä on sekä kilpailu että hakukysyntä (Inference). | F: ostajat etsivät ehkä ilmaista dataa ja löytävät maksullisen paketin. B: "tulostettava kalenteri 2027" -haku voi tuoda ostajia. Kumpaakaan ei ole mitattu. |
| Pinterest | Ei haettu tässä kierroksessa. Ei lukuja. | B: tulostettavat kalenterit ovat yleinen kuvamuoto (Inference). |
| Omistajan omat somekanavat | Seuraajamäärä noin 10 000 on tehtävän mukaan, ei varmennettu (1c-vaihtoehdot.md). Henkilökohtaisia tilejä ei ole tarkasteltu. | Mainonta vaatii mainosmerkinnän, koska omaa tuotetta koskeva julkaisu on markkinointia (KKV-suositus, ks. 1b-kaytannot.md kohta 6). Merkintä "mainos" on turvallisin oletus (Inference). |
| Etsy | 0,20 $ listausmaksu per ilmoitus (1c-vaihtoehdot.md). | Ei käytetä, koska se rikkoo rajoitteen 4. |
| Suomalaiset yrittäjä- ja freelancer-ryhmät | Ei haettu. | Mahdollinen kanava, mutta ryhmien säännöt ja mainontakielto eivät ole tarkistettuja (Inference). |

Yksikään näistä kanavista ei ole mitattu. Ei ole myöskään liikennelukuja, hakusanamääriä eikä konversioarvoja. Tämä on rajoitus, ei tulos.

## 5. Minimitesti: 4 viikkoa

B: vuosikalenteri 2027
- Pienin versio: yksi A4-PDF 2027, jossa on kuukausinäkymät ja pyhät (kohta 3a). Renderöidään kuviksi tässä ympäristössä. Pyhät tarkistetaan kohdan 3a listaa vasten. Julkaistaan yhdessä Payhip Free Forever -kaupassa 9,90 € sis. ALV (7,89 € ilman ALV, 1c-vaihtoehdot.md). Ei mainontaa, vain jo olemassa olevat kanavat, joiden käytön omistaja päättää.
- Yksi mittari: maksettujen myyntien määrä ulkopuolisilta ostajilta 4 viikon aikana. Omat ostot ja kokeilut pois. Myyntiraportin olemassaolo Payhipissä ei ole vahvistettu (Gap).
- Jatka tai lopeta: raja on omistajan päätös ennen julkaisua. Ehdotus: N = 10 maksettua myyntiä ulkopuolisilta (Inference, valinta, ei laskelma). Tavoitteen tahti on 634 kpl / kk (1c-vaihtoehdot.md), joten testi ei osoita tavoitteen toteutumista, vaan sen, onko kysyntää lainkaan.

F: avoimen datan CSV-paketti
- Pienin versio: yksi Tilastokeskuksen taulukko, siivottu CSV, skeema, muutosloki ja lähdeteksti (kohta 3b). Tarkistetaan koodilla lähdetiedostoa vastaan (rivimäärä ja arvot). Julkaistaan Payhip Free Forever -kaupassa 29 € ilman ALV (1c-vaihtoehdot.md).
- Edellytys: aineistokohtainen lisenssitarkistus ennen julkaisua (kohta 3b). Ilman sitä ei julkaista.
- Yksi mittari: sama kuin B, maksetut myynnit ulkopuolisilta ostajilta 4 viikon aikana.
- Jatka tai lopeta: sama ehdotus, N = 10 (Inference). Omistajan päätös ennen julkaisua.

Molemmat testit vaativat omistajan yes:
- Payhip-tilin avaaminen ja julkaisu.
- Lisenssitarkistus (F).
- Mainos- tai somejulkaisut, jos käytetään omia kanavia.

## Sources

1. Payhip, What are the fees (Billing and Upgrading), https://help.payhip.com/article/102-what-are-the-fees (hakutulos, help.payhip.com ei ratkennut tästä ympäristöstä) (accessed 2026-12-15)
2. Sellfy, Payhip Pricing 2026, https://sellfy.com/blog/payhip-pricing/ (hakutulos, kilpailijan blogi) (accessed 2026-12-15)
3. Payhip, Digital EU VAT, https://payhip.com/eu-vat (hakutulos, Payhipin oma sivu) (accessed 2026-12-15)
4. Payhip, Taxes for digital products, https://help.payhip.com/article/174-taxes-for-digital-products (hakutulos, ei avattu) (accessed 2026-12-15)
5. Payhip, Digital EU VAT & UK VAT, https://payhip.com/features/vat-taxes (hakutulos, ei avattu) (accessed 2026-12-15)
6. Payhip, US sales tax, https://help.payhip.com/article/392-us-sales-tax (hakutulos, ei avattu) (accessed 2026-12-15)
7. Fungies, Payhip review 2026, https://fungies.io/payhip-review-2026 (hakutulos, kolmannen osapuolen arvio) (accessed 2026-12-15)
8. Dodo Payments, Payhip review 2026, https://dodopayments.com/blogs/payhip-review (hakutulos, kolmannen osapuolen arvio) (accessed 2026-12-15)
9. Payhip, Contact Form, https://help.payhip.com/article/356-contact-form (hakutulos) (accessed 2026-12-15)
10. Payhip, How to contact the seller, https://help.payhip.com/article/120-how-to-contact-the-seller (hakutulos) (accessed 2026-12-15)
11. Payhip, Refund Request, https://help.payhip.com/article/281-refund-request (hakutulos) (accessed 2026-12-15)
12. Payhip, Protect Yourself Against Chargebacks, https://help.payhip.com/article/287-protect-yourself-against-chargebacks (hakutulos) (accessed 2026-12-15)
13. Payhip, Sell AI Agents Online, https://payhip.com/sell-ai-agents (hakutulos, myyntisivu) (accessed 2026-12-15)
14. Payhip, Sell AI Automation, https://payhip.com/sell-ai-automation (hakutulos, myyntisivu) (accessed 2026-12-15)
15. Payhip, What products are not allowed on Payhip, https://help.payhip.com/article/205-what-products-are-not-allowed-on-payhip (hakutulos) (accessed 2026-12-15)
16. Tuote-5k 1b, käytännöt, /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md, kohdat 1, 5 ja 6 (accessed 2026-12-15)
17. Minilex, peruuttaminen ja digitaalinen sisältö, https://www.minilex.fi/node/107319 (hakutulos, lainattu 1b:stä) (accessed 2026-12-15)
18. KKV, Kuluttajansuojalain uusi 5 a luku, webinaari 13.9.2022, https://www.kkv.fi/uploads/sites/2/kuluttajansuojalain-uusi-5-a-luku_webinaari_13092022.pdf (hakutulos, lainattu 1b:stä) (accessed 2026-12-15)
19. Edilex, uutinen 96542, https://www.edilex.fi/uutiset/96542 (hakutulos, lainattu 1b:stä) (accessed 2026-12-15)
20. STT Info, Vuonna 2027 saadaan kahdeksan arkivapaapäivää, https://www.sttinfo.fi/tiedote/72486654/vuonna-2027-saadaan-kahdeksan-arkivapaapaivaa (hakutulos) (accessed 2026-12-15)
21. publicholidays.fi, Easter 2027 and 2028, https://publicholidays.fi/?p=90 (hakutulos, sivu ei avautunut) (accessed 2026-12-15)
22. WinCalendar, Huhtikuu 2028, https://www.wincalendar.com/Suomi/kalenteri/huhtikuu-2028 (hakutulos) (accessed 2026-12-15)
23. Info Norden, Suomen pyhäpäivät, https://www.norden.org/fi/info-norden/suomen-pyhapaivat (hakutulos, lainattu 1c-vaihtoehdot.md) (accessed 2026-12-15)
24. Finlex, liputuspäiväasetus (PDF), https://www.finlex.fi/api/media/statute/898256/mainPdf/main.pdf (hakutulos, ei avattu, finlex.fi ei ratkennut tästä ympäristöstä) (accessed 2026-12-15)
25. Helsingin yliopiston almanakka, Flag days in Finland, https://almanakka.helsinki.fi/en/flag-days-and-holidays/flag-days-in-finland/ (hakutulos) (accessed 2026-12-15)
26. Tilastokeskus, Miten voit käyttää Tilastokeskuksen tietoja? (käyttöehdot), https://stat.fi/fi/tietoa-meista/tutustu-tilastokeskukseen/lainsaadanto/kayttoehdot (hakutulos, ei avattu, stat.fi ei ratkennut tästä ympäristöstä) (accessed 2026-12-15)
27. Tilastokeskus, Copyright, https://stat.fi/copyright (hakutulos, ei avattu) (accessed 2026-12-15)
28. Tilastokeskus, How can you use Statistics Finland's data (englanti), https://stat.fi/org/lainsaadanto/copyright_en.html (hakutulos) (accessed 2026-12-15)
29. Tilastokeskus, uutinen 11.1.2018, Statistics Finland's open data follows the CC BY 4.0 licence, https://stat.fi/uutinen/statistics-finlands-open-data-follows-the-creative-commons-attribution-40-licence (hakutulos) (accessed 2026-12-15)
30. Tilastokeskus, Terms of use 2018 (vanha), https://mirrors.nic.funet.fi/index/geodata/ehdot/Tilastokeskus_terms_of_use_2018.pdf (hakutulos, vanha) (accessed 2026-12-15)

## Gaps

- Virallista Suomen pyhäpäivä- ja liputuspäivälistaa 2027 ja 2028 ei löytynyt. Finlex ei ratkennut tästä ympäristöstä. 2028-pyhien osalta suurin osa on laskelmia (Inference).
- Liputuspäiväasetuksen numero, voimaantulo ja lista ovat hakutuloksen tiivistelmän varassa (unverified).
- Payhipin ostajaviestien kytkentä pois päältä ei löytynyt. Lomakkeen tai sähköpostiosoitteen poistoa ei vahvistettu.
- Payhipin hyvitysehdot ja käyttöehdot eivät ole luettuja. Agenttien käyttö kaupassa jää auki.
- Payhipin myyjätietojen näkyvyys ostajalle (nimi, osoite) ei löytynyt.
- Payhipin mahdollisuus lisätä kaksi erillistä suostumusrastia ja vahvistusviesti ei löytynyt. Tämä on keskeinen rajoitteen tarkistus B:lle ja F:lle.
- Payhipin kortti- ja prosessorimaksut eivät vahvistuneet.
- Payhipin EU-ALV-väite on Payhipin oma sivu (hakutulos, ei avattu). Merchant of record -kattavuutta ei ole varmistettu kirjanpitäjältä.
- Tilastokeskuksen käyttöehtojen nykyteksti (stat.fi/copyright) ei avautunut. Lähteet ovat hakutuloksia ja vanha 2018-asiakirja.
- Aineistokohtainen lisenssi (kuntien perustiedot) ei ole tarkistettu. Tuottaja ei ole tiedossa.
- CC BY 4.0 -lisenssin URL ja yleinen muutosmerkintävaatimus eivät ole tarkistetut tässä kierroksessa.
- Kanavien hakusanamääriä, liikennettä ja konversioita ei ole mitattu. Ei lukuja.
- Ostajan peruuttamisoikeuden tarkka muotoilu (Finlex, 6 luku) ei ole luettu. Ks. 1b-kaytannot.md kohta 5.
- Ennen sopimusta annettavat tiedot (kuluttajansuojalaki) eivät ole luettu.
- Owner-hyväksyntöjen määrät ovat Inference.
