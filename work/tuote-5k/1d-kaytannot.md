# Tuote-5k, vaihe 1d, askel 2: käytännöt kahdelle kärkiehdokkaalle

Päivä: 2026-12-16. Kärki (1d-vaihtoehdot.md, kierros 2): C, itch.io-pikselitaide-assetpaketti (1), ja B, Gumroad PDF/XLSX-malli (2). Tämä kierros: 15 verkkohakua (budjetti 15), 0 EUR. Kaksi lähdettä ei avautunut tässä ympäristössä (ECB, gumroad.com, DNS-virhe), joten kaikki Gumroadin väitteet ovat hakutulosten tiivistelmiä. itch.io-sivuja ei avattu, vaan väitteet ovat hakutuloksia ja foorumiviestejä.

Ei löytynyt yhtään suomenkielistä lähdettä markkinapaikkojen käytännöille. Verotuksessa viitataan 1b-kaytannot.md:hen (Verohallinto, sivu ei avautunut tässä ympäristössä).

Lyhyesti:
- Gumroad (B) hoitaa EU- ja UK-VAT:n merchant of record -roolissa (Gumroadin ohje, hakutulos). Itch.io (C) ei ole selvä: vanhat lähteet sanovat, että myyjä vastaa verosta suorassa maksussa, ja maksumallin "Collected by itch.io" kohdalla itch.io hoitaa ALV:n (vanhat tiedot, ei vahvistettu).
- Refundit: Gumroadissa myyjä päättää hyvityskäytännön, Gumroadin tuki voi hyvittää myyjän puolesta. Itch.io:ssa hyvitykset hoitaa itch.io:n tuki, eikä kehittäjällä ole päätösvaltaa (forum, hakutulos).
- Automaatio: itch.io:n butler-työkalu voi työntää buildit komentoriviltä API-avaimella (itch.io-dokumentaatio, hakutulos). Gumroadin API:ssa tuotteen päivitys (PUT) on dokumentoitu kolmannen osapuolen peilissä, luonti on ristiriitainen (ks. kohta 4).
- Kysyntää ei ole mitattu kummassakaan kanavassa. Minimitesti on 4 viikkoa, mittarina maksetut myynnit ulkopuolisilta ostajilta.

## 1. Myyjätili ja maksut

### C: itch.io

- Maksumallit (itch.io-dokumentaatio, hakutulos, https://itch.io/docs/creators/payments ):
  - "Collected by itch.io (Payouts)": itch.io kerää rahat ja maksaa myyjälle. Verotiedot (tax identity) annetaan suoraan itch.io:lle, ja kolmas palvelu kerää ja lähettää verolomakkeet vuoden lopussa (hakutulos).
  - "Direct to you": raha menee myyjän omaan PayPal- tai Stripe-tiliin, ja kukin maksunvälittäjä antaa omat verolomakkeensa (hakutulos).
- Vaadittu tunnistautuminen: ei vahvistettu. Verotiedot annetaan Payouts-tilalle. Yrityksen (Oy) tunnistamiseen tarvittavat tiedot (Y-tunnus, tilinumero) eivät selvinneet. (no Finnish source found)
- Kulut: prosessorin maksu useimmille korttimaksuille 0,30 $ + 2,9 % (itch.io-dokumentaatio, hakutulos). Itch.io:n oma osuus oletuksena 10 % (1d-vaihtoehdot.md, hakutulos).
- Yhden kerran verotarkistuksen maksu 3 $, joka peritään myynneistä, ja joka on maksettu itch.io:lle, jos tililla ei ole myyntejä (foorumi, ei vahvistettu). Tästä on vain yksi foorumiviesti.
- Minimimaksu: kolmannen osapuolen opas sanoo, että Payouts-tilassa pitää olla vähintään 5,00 $ saatavilla (hakutulos, ei vahvistettu). Direct-tilassa minimiä ei ole mainittu itch.io-dokumentaatiossa (hakutulos).
- PayPal-maksuun voi tulla myyjän kulu, itch.io ei veloita sitä (foorumi, ei vahvistettu).

### B: Gumroad

- Vaadittu tunnistautuminen: pankkimaksuissa vaaditaan henkilöllisyyden vahvistus. PayPal-maksuissa asiakirjoja ei vaadita (hakutulos, Gumroadin maksuohje, https://gumroad.com/help/article/13-getting-paid ).
- Stripe-vahvistus: Stripe voi pyytää lisätietoja henkilöstä myöhemmin, ja maksut jatkuvat, kun vahvistus on tehty (hakutulos, sama ohje).
- Viiveaika: kaikilla myynneillä on vähintään 7 päivän pidätys ennen maksua (hakutulos).
- Minimimaksu: ristiriitainen. Gumroadin ohje sanoo 10 $ (hakutulos, https://gumroad.com/help/article/260-your-payout-settings-page ), useat muut lähteet sanovat 100 $ (hakutulos, kolmannen osapuolen). Ei ratkaistu (unverified).
- Kulut: 10 % + 0,50 $ suorasta myynnistä, Discover 30 % (ks. 1d-vaihtoehdot.md). PayPal-maksun 2 % on kolmannen osapuolen tieto (hakutulos).
- Veroilmoitus ei-USA-myyjälle (esim. W-8-lomake): ei löytynyt (Gap).
- Tilin omistajatietoa (Oy) ei löytynyt. (no Finnish source found)

## 2. Asiakasyhteys, hyvitykset ja chargebackit

### C: itch.io

- Ostajat: kommentit ja kysymykset sivulla (ei vahvistettu, miten ne poistetaan). Kommenttien tai arvostelujen pois kytkemistä ei löytynyt (Gap).
- Hyvitykset: ostaja pyytää hyvitystä itch.io:n tuelta. Hyvitys tehdään alustatasolla, ja kehittäjä näkee hyvitetyt ostot hallintanäkymässä. Kehittäjällä ei ole päätösvaltaa yksittäisissä hyvityksissä. Hyvitys sallitaan, jos tuote ei toimi tai ei vastaa kuvausta. Muuten tapaukset ratkaistaan tapauskohtaisesti, ja aikarajaa ei ole julkaistu (itch.io-foorumi ja staff-vastaus, hakutulos, https://itch.io/t/129454/how-are-refunds-handled ). (no Finnish source found)
- Jos myyjä ei vastaa: itch.io:n sääntöä ei löytynyt (Gap). Inference: koska hyvitys kuuluu itch.io:lle, ostajan pitää ottaa yhteyttä tukeen, ja hiljaisuus ei todennäköisesti ole myyjän ongelma. Tätä ei ole vahvistettu.
- Chargebackit: maksunvälittäjän käsittelemiä, ei käsitelty tässä tarkemmin (Gap).
- Huomio: 1b-kaytannot.md kohta 5 (peruuttamisoikeus digitaalisessa sisällössä) pätee myös tähän. Suostumus ja vahvistus ennen toimitusta ovat EU-kuluttajalle pakollisia. itch.io:n checkout-kenttiä ei tarkistettu.

### B: Gumroad

- Hyvitykset: Gumroadin ohjeen mukaan myyjä voi asettaa oman hyvityskäytännön ja antaa hyvityksen itse. Myyjä voi valita myös "ei hyvityksiä" -käytännön. Gumroadin tuki voi hyvittää myyjän puolesta käytännön mukaan (hakutulos, https://gumroad.com/help/article/51-what-is-gumroads-refund-policy ). (no Finnish source found)
- Chargebackit: kortinhaltija voi tehdä chargebackin milloin tahansa. Liian monta onnistunutta riitaa voi johtaa tilin jäädyttämiseen (hakutulos, https://gumroad.com/help/article/134-how-does-gumroad-handle-chargebacks ).
- Kommentit ja arvostelut: asetusta ei löytynyt (Gap).
- Jos myyjä ei vastaa: Gumroadin sääntöä ei löytynyt (Gap). Inference: ostajan viesti ohjautuu myyjälle, joten vastaamattomuus lisää chargeback-riskiä (ei lähdettä).
- Fraud: Gumroad ei voi jättää hyvittämättä varastettuja rahoja (hakutulos, sama ohje).

## 3. ALV ja verot

Lähtökohta (1b-kaytannot.md kohta 1, 1c-kaytannot.md): Suomen kuluttajamyynnin ALV on 25,5 % (Verohallinto, hakutulos, sivu ei avautunut, 1b:n kirjaus, unverified). EU-kuluttajamyynnin verotus tapahtuu kuluttajan kotimaassa. Itsehoidossa pieni yritys voi pysyä 10 000 euron rajassa, tai rekisteröityä OSS:ään (1b, Verohallinto, hakutulos). Raja koskee myyjää, jolla on sijoittautuminen yhteen jäsenmaahan (1b, Inference, ei varmennettu).

### B: Gumroad

- EU- ja UK-VAT: Gumroad kertoo keräävänsä ja tilittävänsä VAT:n EU- ja UK-myynneistä digitaalisille tuotteille, eikä myyjän tarvitse ilmoittaa sitä itse (Gumroadin ohje, hakutulos, https://gumroad.com/help/article/10-dealing-with-vat ja https://gumroad.com/help/article/121-sales-tax-on-gumroad ). (no Finnish source found)
- Myyntivero USA:ssa ja muualla: lähteet ovat ristiriitaisia. Gumroadin omat sivut sanovat kattavansa kaikki myyntiverot, mutta kolmannen osapuolen lähteet eroavat (esim. Creem-blogi, hakutulos, kilpailija). Ei ratkaistu (unverified).
- Inference: jos Gumroad on MoR EU:ssa, KYROBOT Oy ei todennäköisesti tarvitse OSS-rekisteröintiä B:n EU-myynnille, eikä 10 000 euron raja koske sitä. Kirjanpitäjän on vahvistettava tämä ennen julkaisua.
- Inference: tuloveroa ja kirjanpitoa Gumroadin myynnistä ei poista MoR-järjestely. Yhtiön on kirjattava tulot ja kulut.
- Kirjanpitäjän vahvistettava: kyllä.

### C: itch.io

- ALV-käytäntö ei ole vahvistettu nykyisellä ohjeella. Vanhat itch.io-viestit (2015 ja myöhemmät) sanovat, että itch.io ei voi hoitaa veroja suorassa maksussa (direct-to-you), koska raha menee suoraan myyjälle. Ostajan IP- ja laskutusosoitteita voi käyttää MOSS-ilmoitukseen (foorumi, vanha, ei vahvistettu). (no Finnish source found)
- Payouts-mallissa itch.io kertoo lisäävänsä maakohtaisen veron ja tilittävänsä EU:lle neljännesvuosittain (itch.io-päivitys, hakutulos, ajankohta epäselvä).
- Inference: C:n maksutavan mukaan (Payouts tai Direct) myyjän ALV-velvoite on joko itch.io:n tai myyjän. Tämä on ratkaistava ennen julkaisua. Jos Direct, B:n tapaan OSS-raja koskee myyjää (1b).
- Kirjanpitäjän vahvistettava: kyllä.

## 4. AI-sisältö ja automaatio

### C: itch.io

- AI-sääntö (hakutulos, PC Gamer ja Game Developer, ei avattu): asset-tekijän on ilmoitettava generatiivisen AI:n käyttö, ja ilmoittamaton AI-sisältö poistetaan hakuindeksistä. Sääntö ei kiellä AI-sisältöä (ks. 1d-vaihtoehdot.md, rajoite 6).
- Agentit voivat ladata buildit: butler-työkalu, komento "butler push <kansio> user/game:channel", API-avain (itch.io-dokumentaatio, https://itch.io/docs/butler/login.html ja https://itch.io/docs/butler/pushing , hakutulokset). Avain on salainen, sen luo omistaja API-avainsivulta.
- Forum-havainnot: avaimen ympärillä olevat välilyönnit ja rivinvaihto aiheuttavat virheitä (ei vahvistettu, forum).
- Sivun luonti, hinta, kuvaus ja AI-ilmoitus: agentti voi todennäköisesti kirjoittaa tekstit, mutta sivun muokkausta API:n kautta ei tarkistettu (Gap).
- Julkaisu: ei tarkistettu, vaatiiko julkaisu omistajan napsautuksen joka kerta (Gap). Inference: omistaja luo API-avaimen ja hyväksyy sisällön kerran, minkä jälkeen agentti voi työntää uudet buildit, jos omistaja sallii sen.
- Palveluehdot automaatiosta: ei luettu (Gap).

### B: Gumroad

- AI-sääntö: Gumroadin AI-ilmoitusvaatimusta ei löytynyt (hakutulos). Kiellettyjen tuotteiden sivun välimuisti on vuodelta 2019 (ks. 1d-vaihtoehdot.md, rajoite 6). Ei ratkaistu (unclear).
- API: Gumroad API v2 (kolmannen osapuolen peili Mintlify, ei virallinen Gumroadin sivu, hakutulos):
  - Päivitys: PUT https://api.gumroad.com/v2/products/:id, scope "edit_products" (https://www.mintlify.com/antiwork/gumroad/api/products/update , hakutulos). Tuote haetaan ulkoisella ID:llä tai permalinkillä.
  - Luonti: peili sanoo POST /v2/products olevan toteuttamaton ja palauttavan 404:n, ja ohjaa luomaan tuotteet hallintanäkymässä (https://www.mintlify.com/antiwork/gumroad/api/products/create , hakutulos). Toisen hakutuloksen mukaan luonti toimii. Ristiriita.
  - Gumroadin oma API-sivu (https://gumroad.com/api ) ei avautunut.
- Agentti voi siis päivittää tuotteen tekstejä ja hintaa API:lla, jos omistaja luo tokenin ja hyväksyy muutokset. Luonti ja julkaisu on tarkistettava ennen käyttöä (Gap).
- Julkaisun klikkaus: ei tarkistettu (Gap).

## 5. Ostajien löytyminen ilman maksettua mainontaa

Markkinapaikan oma löytökeino (lähteissä):

### C: itch.io

- Itch.io:n oma "top sellers" -sivu asset packeille (tag asset-pack) ja viimeisen 7 päivän lista (hakutulos, https://itch.io/game-assets/top-sellers/store/tag-asset-pack , https://itch.io/game-assets/top-sellers/last-7-days/store ). Sivuilla ei ole lukuja, mutta niiden nimi viittaa myyntijärjestykseen (Inference).
- Hakutoiminto ja tagit: ei tarkistettu (Gap).
- AI-ilmoituksen puuttuminen poistaa tuotteen hakuindeksistä (hakutulos, ks. kohta 4). Tämä on löytämiseen vaikuttava ehto.

Inference: uusi tuote ei todennäköisesti näy top sellers -listalla ennen ensimmäisiä myyntejä. Löytyminen perustuu tageihin, hakuun ja mahdollisiin muihin kanaviin. Tätä ei ole mitattu. Ei lukuja.

### B: Gumroad

- Gumroad Discover: markkinapaikan oma löytökanava, jossa myynti maksaa 30 % (hakutulos, 1d-vaihtoehdot.md). Yksi lähde sanoo, että Discoverin provisio voi olla korkeampi "boosted rankings" -tilassa (kolmannen osapuolen, ristiriidassa). (no Finnish source found)
- Discover-lista ja järjestys: ei luettu (Gap). Gumroadin "Featured products" -sivu on olemassa (otsikkohaku), mutta sisältöä ei luettu.

Inference: Discover-listalle pääsy ja järjestys riippuvat myynnistä tai provisiosta, ei vahvistettu. Ilman Discoveria B:n löytyminen perustuu omaan liikenteeseen.

Ei kanavakohtaisia liikenne- tai konversiolukuja. Ei hakusanamääriä. Ei lukuja.

## 6. Minimitesti

Pienin versio, jonka agentit voivat rakentaa ja tarkistaa tässä ympäristössä: yksi C-paketti (ensisijainen), B vaihtoehtona.

### C: pikselitaidepaketti, 4 viikkoa

- Sisältö: yksi paketti, esim. tiilikartta 16 × 16 tai 32 × 32 pikseliä, enintään 16 väriä yhdestä paletista, PNG läpinäkyvällä taustalla, lisenssitiedosto, lyhyt README ja AI-ilmoitus (Inference, koko ja väriraja ovat omia oletuksia).
- Agenttien tehtävät: taiteen tuottaminen koodilla tai ilmaisella Piskel-työkalulla (ks. 1d-vaihtoehdot.md, C), koodilla tarkistettava lista (koko, väriraja, läpinäkyvyys, tiedostonimet, lisenssi, AI-ilmoitus), README:n kirjoitus, buildin työntäminen butlerilla, kun avain on olemassa.
- Laadun arviointi: agentti voi tarkistaa teknisesti, mutta ei arvioi ostajan halua. Ihmisen arvio on "unclear". Vaihtoehto: 3-5 ulkopuolista pikselitaiteilijaa antaa palautteen, mutta yhteydenotto vaatii omistajan päätöksen (ks. kohta 4, ei tehty).
- Aikataulu (Inference): viikko 1 tilit ja verot, viikko 2 julkaisu, viikot 2-4 mittaus.
- Mittari (yksi): maksetut myynnit ulkopuolisilta ostajilta neljän viikon aikana. Oma osto ja kokeilut pois.
- Jatka tai lopeta: ehdotus N = 10 maksettua myyntiä (Inference, valinta, ei laskelma). Jos alle 10, lopeta tai muuta tuote. Jos 10 tai enemmän, jatka ja mittaa seuraava kanava.
- Mittakaava: 10 myyntiä × 10 $ = 100 $ (Inference). Tavoitteen 543 kpl / kk tahtiin tulee noin 18 myyntiä päivässä (Inference, 543 / 30). Testi ei osoita tavoitteen toteutumista, vaan sen, onko kysyntää lainkaan.
- Kustannus: 0 EUR oletus. Tilin avaaminen itch.io:lla, butler ja Piskel ovat ilmaisia (lisenssejä ja maksuja ei tarkistettu, Gap). Verotarkistus voi maksaa (3 $ foorumi, ei vahvistettu).

### B: vaihtoehto, PDF-budjettipohja, 4 viikkoa

- Sisältö: yksi PDF tai XLSX, lyhyt kuvaus ja lisenssiteksti. Koodilla tarkistettava rakenne ja kaavat (Inference).
- Julkaisu Gumroadissa, 19 $ (oletus). Discover-osuus 30 % tai suora myynti 10 % + 0,50 $ + korttimaksu.
- Mittari ja jatkoraja samat kuin C:llä.

### Omistajan täytettävät ja hyväksyttävät asiat

- C: itch.io-tilin luominen, verotiedot (tax identity), maksutavan valinta (Payouts tai Direct), API-avaimen luominen butleria varten (salainen, ei jaeta), AI-ilmoitustekstin hyväksyntä, hinnan ja sisällön hyväksyntä, julkaisu (tai lupa agentin työntämiseen), ALV-päätös kirjanpitäjältä.
- B: Gumroad-tilin luominen, henkilöllisyyden vahvistus pankkimaksuja varten, hyvityskäytännön valinta, Discover-mukaantulon hyväksyntä, API-tokenin luominen (jos agentti muokkaa tuotetta), ALV-päätös kirjanpitäjältä.
- Molemmat: kirjanpitäjän tarkistus ALV:lle ja tuloverolle (Oy), kuluttajan peruuttamisoikeus digitaaliselle sisällölle (1b kohta 5, 1c kohta 2) ja ostoprosessin rastit.
- Lista ei sisällä omistajan henkilötietoja tai tilitietoja.

## Sources

1. itch.io, Payments (creators), https://itch.io/docs/creators/payments (hakutulos) (accessed 2026-12-16)
2. itch.io, Logging in (butler), https://itch.io/docs/butler/login.html (hakutulos) (accessed 2026-12-16)
3. itch.io, Pushing builds with butler, https://itch.io/docs/butler/pushing (hakutulos) (accessed 2026-12-16)
4. itch.io, Updates to seller accounts, payouts and tax interview, https://itch.io/updates/updates-to-itchio-seller-accounts-payouts-tax-interview (hakutulos, otsikko, ei avattu) (accessed 2026-12-16)
5. itch.io, A new payout system and an update to handling VAT, https://itch.io/updates/a-new-payout-system-and-an-update-to-handling-vat (hakutulos, ajankohta epäselvä) (accessed 2026-12-16)
6. itch.io, Getting ready for VAT in 2015 (vanha), https://itch.io/updates/getting-ready-for-vat-in-2015 (hakutulos, vanha) (accessed 2026-12-16)
7. itch.io forum, How are refunds handled, https://itch.io/t/129454/how-are-refunds-handled (hakutulos, käyttäjien ja staffin viestejä) (accessed 2026-12-16)
8. itch.io, Top sellers, tag asset pack, https://itch.io/game-assets/top-sellers/store/tag-asset-pack (hakutulos) (accessed 2026-12-16)
9. itch.io, Top sellers last 7 days, https://itch.io/game-assets/top-sellers/last-7-days/store (hakutulos) (accessed 2026-12-16)
10. PC Gamer, itch.io requires asset creators to disclose generative AI, https://www.pcgamer.com/software/platforms/indie-distribution-platform-itch-io-now-requires-asset-creators-to-disclose-the-use-of-generative-ai-in-their-work (hakutulos) (accessed 2026-12-16)
11. Game Developer, itch wants asset creators to disclose AI, https://gamedeveloper.com/production/itch-wants-asset-creators-to-disclose-when-they-ve-used-generative-ai (hakutulos) (accessed 2026-12-16)
12. Gumroad, Getting paid, https://gumroad.com/help/article/13-getting-paid (hakutulos, sivu ei avautunut) (accessed 2026-12-16)
13. Gumroad, Your payout settings page, https://gumroad.com/help/article/260-your-payout-settings-page (hakutulos) (accessed 2026-12-16)
14. Gumroad, What is Gumroad's refund policy, https://gumroad.com/help/article/51-what-is-gumroads-refund-policy (hakutulos) (accessed 2026-12-16)
15. Gumroad, How does Gumroad handle chargebacks, https://gumroad.com/help/article/134-how-does-gumroad-handle-chargebacks (hakutulos) (accessed 2026-12-16)
16. Gumroad, Dealing with VAT, https://gumroad.com/help/article/10-dealing-with-vat (hakutulos) (accessed 2026-12-16)
17. Gumroad, Sales tax on Gumroad, https://gumroad.com/help/article/121-sales-tax-on-gumroad (hakutulos) (accessed 2026-12-16)
18. Gumroad, Gumroad's fees, https://gumroad.com/help/article/66-gumroads-fees.html (hakutulos, sivu ei avautunut, tiivistelmä) (accessed 2026-12-16)
19. Gumroad, Featured products (Business and money / Accounting), https://gumroad.com/business-and-money/accounting (hakutulos, otsikko) (accessed 2026-12-16)
20. Gumroad, Prohibited products and activities, https://gumroad.com/prohibited (hakutulos, välimuisti 2019) (accessed 2026-12-16)
21. Gumroad API v2, products update (Mintlify-peili, ei virallinen), https://www.mintlify.com/antiwork/gumroad/api/products/update (hakutulos) (accessed 2026-12-16)
22. Gumroad API v2, products create (Mintlify-peili, ei virallinen), https://www.mintlify.com/antiwork/gumroad/api/products/create (hakutulos, ristiriitainen) (accessed 2026-12-16)
23. Creem, VAT penalties for digital products (kilpailija, ei virallinen), https://www.creem.io/blog/vat-penalties-digital-products (hakutulos) (accessed 2026-12-16)
24. Piskel, free online editor for pixel art, https://piskelapp.com (hakutulos) (accessed 2026-12-16)
25. Verohallinto, Tele-, lähetys- ja sähköisten palvelujen arvonlisäverotus (1b:n kautta), https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ (hakutulos, sivu ei avautunut; lainattu 1b-kaytannot.md kohta 1) (accessed 2026-12-16)
26. Tuote-5k 1b, käytännöt, /home/user/taitomaatti/work/tuote-5k/1b-kaytannot.md, kohdat 1 ja 5 (accessed 2026-12-16)
27. Tuote-5k 1c, käytännöt, /home/user/taitomaatti/work/tuote-5k/1c-kaytannot.md, kohta 2 (accessed 2026-12-16)
28. Tuote-5k 1d, vaihtoehdot, /home/user/taitomaatti/work/tuote-5k/1d-vaihtoehdot.md (kärki, hinnat ja rajoitteet) (accessed 2026-12-16)

## Gaps

- Ei suomenkielisiä lähteitä markkinapaikoille, verotukseen eikä Oy:n tunnistautumiseen. Verotiedot tulevat 1b:stä (sivu ei avautunut).
- gumroad.com ja itch.io:n omat ohjesivut eivät avautuneet. Kaikki Gumroad-väitteet ovat hakutuloksia. itch.io-väitteet ovat dokumentaatio-hakutuloksia ja foorumiviestejä.
- Gumroadin minimimaksu: 10 $ tai 100 $ (ristiriita). Ei ratkaistu.
- itch.io:n Payouts-minimi 5 $ on kolmannen osapuolen oppaan väite, ei vahvistettu. Direct-tilan minimiä ei löytynyt.
- itch.io:n verotiedon ja Oy:n tunnistautumisen vaatimukset eivät selvinneet. Yhden kerran 3 $ verotarkistus on foorumiviesti.
- Gumroadin W-8-tai vastaava veroilmoitus ei-USA-myyjälle: ei löytynyt.
- Gumroadin ALV: EU/UK-MoR on Gumroadin ohje (hakutulos), mutta USA-myyntivero ja muut alueet ovat ristiriitaisia. Ei ratkaistu.
- itch.io:n nykyinen ALV-käytäntö: ei löytynyt viranomaista tai nykyistä ohjetta. Vanhat lähteet ovat 2015 ja sen jälkeen.
- Kommenttien ja arvostelujen poisto (molemmat): ei löytynyt.
- Viestiin vastaamattomuuden seuraukset (molemmat): ei löytynyt sääntöä.
- Gumroadin Discoverin provisio: 30 % vs. korkeampi "boosted" -tilassa. Ristiriita.
- Gumroadin API: luonti on ristiriitainen (404 vs. toimii). Gumroadin virallinen API-sivu ei avautunut.
- Itch.io:n API tai butler-komennot sivun muokkaukseen: ei löytynyt. Vain build-työntö on dokumentoitu.
- Gumroadin AI-sääntö: ei löytynyt.
- Itch.io:n hakutoiminto ja tagit: ei tarkistettu.
- Pikselitaiteen laatu: ei arvioitu, eikä ostajan arviota voi tehdä agentilla. Ihmisen arviointi on unclear.
- Kysyntä: ei yhtään lukua kummallekaan kanavalle.
- Lisenssit: butler, Piskel ja mahdolliset kirjastot eivät ole tarkistettuja.
