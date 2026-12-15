# Tuote-5k, vaihe 1b, askel 2: käytännön vaatimukset itsepalvelu-digituotteelle Suomesta

Päivätty: 2026-12-15. Tehty yhdellä workerkierroksella, enintään 15 verkkohakua (kierros 1). Kierros 2 (korjaukset): 3 verkkohakua lisää, yhteensä 4 kierroksella 2, budjetti 6. Verohallinnon sivut (vero.fi), Paytrailin hinnasto, Paddlen hinnasto ja Lemon Squeezyn oma hinnasto eivät avautuneet tästä ympäristöstä, joten niiden väitteet perustuvat hakutulosten katkelmiin. Ne on merkitty niin. Apple Developer -sivu on avattu checkerin toimesta, ei tämän workerin.

Lyhyesti: EU-kuluttajamyynti kannattaa hoitaa merchant of record -palvelun kautta, koska sen jälkeen VAT ei jää omistajalle. Vercelin ilmainen taso ei salli kaupallista käyttöä. Google Playn rekisteröinti maksaa 25 USD kertaluonteisesti. Applen kehittäjätilin vuosimaksu on 99 USD vuodessa (checkerin avaama sivu, ks. kohta 3). Lemon Squeezy saattaa olla suljettu uusilta asiakkailta (hakutulos, vahvistamaton, ks. kohta 2). Kuluttajan peruuttamisoikeuden menetys edellyttää nimenomaista suostumusta ja vahvistusta.

## 1. Arvonlisävero digitaalisista palveluista

Suomalaiset kuluttajat:
- Sähköisten palvelujen verotus Suomessa: Verohallinnon ohjeen mukaan sovellettava verokanta on 25,5 %. Vanhempi ohje mainitsee 24 %, joten lähteet ovat ristiriidassa, ja uudempi luku on todennäköisesti oikea (Inference). Lähde: https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ (hakutulos, sivu ei avautunut).
- Verohallinnon mukaan sähköiset palvelut verotetaan ostajan sijoittautumismaassa, ja ratkaisevaa ei ole se, onko ostaja kuluttaja vai yritys (sama lähde, hakutulos).
- Käytännössä: kuluttajahinnat sisältävät 25,5 % veron. Jos myyt suomalaisille kuluttajille itse, pitää laskuttaa suomalainen alv ja hoitaa ilmoitukset (Inference).

Muut EU-maiden kuluttajat:
- Verotus tapahtuu kuluttajan kotimaassa. Myyjän on joko rekisteröidyttävä alv-velvolliseksi jokaisessa maassa tai käytettävä OSS-erityisjärjestelmää (https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ ja https://vero.fi/yritykset-ja-yhteisot/yritystoiminta/uusi-yritys/kasvuyritykset/sahkoiset-palvelut-arvonlisaverotuksessa/, hakutulokset).
- Raja: vuotuinen arvonlisäverotta laskettu EU-laajuinen liikevaihto tele-, lähetys- ja sähköisistä palveluista ja etämyynnistä on enintään 10 000 euroa, ja raja ei ylittynyt edellisenä vuonna. Tällöin voi verottaa suomalaisella alvilla. Ylitys vaatii kohdemaan alvin. Lähde: https://www.vero.fi/yritykset-ja-yhteisot/verot-ja-maksut/arvonlisaverotus/ulkomaankauppa/arvonlis%C3%A4veron-erityisj%C3%A4rjestelm%C3%A4t-onestopshop/ (hakutulos, sivu ei avautunut). Raja-arvo lasketaan palveluista vuodesta 2021 alkaen (sama lähde). Huomio: raja koskee lähteen mukaan myyjää, jolla on sijoittautuminen yhteen jäsenmaahan (Inference, ei varmennettu).
- OSS voi ottaa vapaaehtoisesti myös alle rajan (sama lähde).
- Muutos on lausuntokierroksella tai hallituksen esityksenä: HE 78/2026 muuttaisi 10 000 euron raja-arvon soveltamista EU-direktiivin mukaiseksi. Hyväksymistilannetta en varmistanut (unverified). Lähde: https://www.edilex.fi/he/20260078 (hakutulos).
- ViDA: sähköinen laskutus ja liiketoimikohtainen raportointi tulevat pakollisiksi EU:n rajat ylittävissä liiketoimissa 1.7.2030 alkaen. Lähde: https://vero.fi/tietoa-verohallinnosta/uutishuone/verotuksen_muutoksia/digiajan-lainsäädäntöpaketti-vida-nykyaikaistaa-arvonlisäverotusta/ (hakutulos).

Yritysasiakkaat EU:ssa:
- Suomen alvia ei peritä. Ostaja maksaa veron käännetyn verovelvollisuuden perusteella, ja laskuun merkitään "Reverse charge". Lähde: https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ (hakutulos).

EU:n ulkopuoliset kuluttajat ja yritykset:
- Suomen alvia ei peritä, koska myyntimaa ei ole Suomi. Lähde: sama Verohallinnon ohje (hakutulos).

Mitä tämä tarkoittaa pienelle myyjälle:
- Jos myyt kuluttajille EU:ssa, sinulla on kaksi reittiä: pysyä 10 000 euron rajan alla ja verottaa suomalaisella alvilla, tai käyttää merchant of record -palvelua, joka hoitaa kohdemaan veron (ks. kohta 2). Jälkimmäinen on käytännössä helpompi, mutta maksaa palkkion (Inference).
- Suomen alv-rekisteröinnin oma alaraja ei tullut esiin hauissa. (unverified)

## 2. Merchant of record vs. maksunvälittäjä

Merchant of record (MoR), jotka hoitavat veron:

- Paddle: listahinta 5 % + 0,50 USD per checkout-tapahtuma, ei kuukausimaksua (https://www.paddle.com/pricing, hakutulos, sivu ei avautunut). Paddle kertoo hoitavansa maksut, verot, petokset, takaisinveloitukset ja tilausten hallinnan (sama lähde). Lähde kolmannen osapuolen blogi: https://checkoutpage.com/blog/paddle-pricing. Hakutulosten mukaan tuotteet alle 10 USD ja laskutus vaativat räätälöidyn hinnan (sama lähteet, ei varmennettu). Esimerkki: 0,50 USD on 10 % 5 dollarin myynnistä, ja 5 % lisää 0,25 USD, eli yhteensä noin 15 % 5 dollarin myynnistä (Inference, laskelma, ei kelvollinen standardihinta alle 10 USD tuotteille, ks. edellinen rivi).
- Paddlen kansainvälisestä 1,5 %:n lisästä ei löytynyt lähdettä. Lisä näkyy Lemon Squeezy -lähteissä (ks. seuraava rivi), joten väitettä Paddlen lisästä ei voi tehdä (unverified).
- Lemon Squeezy: Stripe osti yhtiön heinäkuussa 2024. Lähde: https://techcrunch.com/2024/07/26/stripe-acquires-payment-processing-startup-lemon-squeezy/ (hakutulos). Hinta: useat hakutuloksen lähteet kertovat 5 % + 0,50 USD per tapahtuma. Lemon Squeezyn oma docs-sivu (https://docs.lemonsqueezy.com/help/getting-started/fees) ei avautunut, joten hinta on unverified. Lähteet kertovat lisistä: kansainvälinen 1,5 %, PayPal 1,5 %, tilausmaksu 0,5 % (kolmannen osapuolen sivut, unverified). Yhden lähteen mukaan kansainvälisistä pankkimaksuista peritään 1 % (unverified). Lähteet ovat ristiriitaisia.
- Lemon Squeezy, varoitus: yksi hakutulos (checkoutpage.com-sivun banneri) väittää, että Lemon Squeezy lopettaa toimintansa 31.3.2027 ja uudet rekisteröitymiset päättyivät 16.11.2026 (https://checkoutpage.com/tools/lemon-squeezy-fee-calculator, hakutulos). Tätä ei vahvistettu muualta hauista. Jos väite pitää paikkansa, Lemon Squeezy ei ole käytettävissä uusille tileille. Tarkista ennen päätöstä Lemon Squeezyn omalta sivulta (unverified).
- Gumroad: ei tutkittu (Gap).

Tavalliset maksunvälittäjät:

- Stripe: kortti-hinta Euroopassa 1,5 % + 0,25 € (WooCommerce-dokumentaatio, https://woocommerce.com/document/woocommerce-payments/fees-and-debits/fees/, kolmannen osapuolen dokumentaatio, hakutulos). Stripen oma Suomen-sivu ei näyttänyt tätä hintaa hakutuloksessa (https://stripe.com/en-fi/payments/pricing). Eri lähde antaa 1,4 % + 0,25 € (laskuri-sivu, ei virallinen). Stripe ei hoida EU-alvia automaattisesti ilman erillistä palvelua (Inference). Stripe Tax -palvelun hinta tutkimatta (Gap). (no Finnish source found)
- Paytrail: suomalainen maksunvälittäjä. Hakutuloksen mukaan sivu kertoo PayPal-maksujen olevan erillisiä ja uusille asiakkaille on yksi kuukausi ilman kuukausimaksua. Omnichannel-paketissa on 24 kuukauden sitoutumisaika (https://www.paytrail.com/en/pricing, hakutulos, sivu ei avautunut). Paketin kuukausihinta ei varmistunut (Gap). Paytrail ei hoida EU-alvia MoR-tavalla (Inference, ei lähdettä).

Yhteenveto: MoR-palvelu hoitaa EU-alvin ja on prosentuaalisesti kalliimpi. Pelkkä maksunvälittäjä ei hoida alvia, ja sen kanssa myyjä vastaa itse veroista (Inference). Paddlessa ei ole kuukausimaksua listahinnan mukaan (hakutulos). Paytrailin ehdot eivät ole selvät: uusille asiakkaille on ilmainen kuukausi, mutta Omnichannel-paketissa on 24 kuukauden sitoutuminen (hakutulos). Lemon Squeezyn saatavuus on epävarma (ks. yllä). Tämä pitää varmistaa suoraan palvelun hinnastosta.

## 3. App storet

Apple App Store:
- Small Business Program: 15 % provisio, kun tuotot ovat enintään 1 miljoona USD vuodessa. Tämä perustuu vuoden 2020 Applen ilmoitukseen (https://apple.com/newsroom/2020/11/apple-announces-app-store-small-business-program, hakutulos) ja hakutulokseen (no Finnish source found). Nykyinen ehto ei varmistunut (unverified). Applen ilmoittautumissivu puhuu 15 %:sta enimmäkseen digitaalisille tuotteille (https://developer.apple.com/news/?id=6lyxewwp, hakutulos, no Finnish source found).
- Vuosittainen kehittäjämaksu: 99 USD per jäsenyysvuosi, alueellinen hinnoittelu mahdollinen (https://developer.apple.com/programs/enroll/, avattu checkerin toimesta, ks. 1b-kaytannot.check.md; no Finnish source found). Maksu on pakollinen App Storen ja macOS-jakelun kannalta (Inference). Pidä se ennakkona kulueränä.

Google Play:
- Kertamaksu: 25 USD rekisteröintimaksu (https://support.google.com/googleplay/android-developer/answer/112622, hakutulos; no Finnish source found).
- Palvelumaksu digitaalisista tuotteista ja palveluista, vanha taulukko: 15 % ensimmäisistä 1 miljoonasta USD:sta vuodessa, sen yli 30 % (sama lähde, hakutulos). Tilaukset: 15 % automaattisesti uusiutuville tilauksille (sama lähde; https://android-developers.googleblog.com/2021/10/evolving-business-model.html?m=0 , hakutulos, vuoden 2021 ilmoitus).
- Uudempi muutos: hakutuloksen mukaan palvelumaksu alkaisi 30.6.2026 alkaen (aloitus USA, EEA ja Iso-Britannia) 10 % ensimmäisestä miljoonasta USD:sta, lisäksi 5 % laskutusmaksu. Taulukko oli hakutuloksessa hajanainen, ja sen tarkkuus ei ole varmennettu (unverified). Tarkista ennen päätöstä Google Playn omalta sivulta.
- Google ei ole vuosimaksu. Mutta 25 USD on maksu, joka rikkoo 0 euron budjetin, ellei sitä makseta myynnistä.

Huomio: App storen käyttö vaatii tilin ja usein maksuja (omistajan hyväksyntä). Verkkosovellus välttää storen provision, mutta vaatii oman maksuratkaisun (Inference).

## 4. Ilmainen hosting ja käyttökustannukset

Vercel:
- Hobby-taso on vain henkilökohtaiseen, ei-kaupalliseen käyttöön. Kaupallinen käyttö vaatii Pro- tai Enterprise-tason. Lähde: https://vercel.com/docs/limits/fair-use-guidelines ja https://vercel.com/docs/plans/hobby (hakutulokset, no Finnish source found). Tämän takia Vercelin ilmainen taso ei sovi myytävälle palvelulle.

Netlify:
- Free-taso: 300 krediittiä kuukaudessa, 0 $ (https://netlify.com/pricing, hakutulos; no Finnish source found). Krediitit eivät siirry seuraavaan kuukauteen. Kun raja tulee vastaan, odotetaan tai päivitetään maksulliseen.
- Kaupallinen käyttö: Netlifyn oma blogi sanoo, että Free-tasolla voi julkaista kaupallisia projekteja (https://www.netlify.com/blog/introducing-netlify-free-plan, hakutulos; no Finnish source found). Tämä on yhtiön oma julkinen kuvaus, ei käyttöehto. Virallista käyttöehtoa ei tarkistettu (unverified).

Cloudflare Pages:
- Ilmainen taso: 500 buildia kuukaudessa, 20 minuutin build-aikaraja, yksi build kerrallaan, 20 000 tiedostoa per sivusto (https://developers.cloudflare.com/pages/platform/limits , hakutulos; no Finnish source found).
- Kaupallinen käyttö ilmaisella tasolla: kolmannen osapuolen blogit sanovat sallittua, mutta Cloudflaren oma käyttöehto ei avautunut (unverified). Gap.

Supabase:
- Ilmainen taso: enintään kaksi aktiivista ilmaista projektia. Projekti voidaan pysäyttää, jos tietokantatoiminta on vähäistä viikon ajan. Palautusaika 90 päivää nykydokumentaation mukaan (https://supabase.com/docs/guides/platform/free-project-pausing , hakutulos). Tietokannan koko 0,5 Gt per projekti (https://supabase.com/changelog/33121-relaxing-database-size-limit-on-free-plan-0-5-gb-database-size-per-project , hakutulos). Pro-projekteja ei pysäytetä epäaktiivisuuden takia (sama hakutulos). (no Finnish source found)
- Kaupallinen käyttö ilmaisella tasolla: ei tarkistettu (Gap).

AI-API:
- Kustannus skaalautuu käytön mukaan: hinta määräytyy tokeneiden mukaan, ja syöte ja tuotos hinnoitellaan erikseen. Virallinen hinnasto: https://platform.claude.com/docs/en/about-claude/pricing (hakutulos; no Finnish source found). Hakutulosten yksittäiset hintaluvut olivat ristiriitaisia, joten en anna lukuja (unverified).

## 5. Kuluttajansuojan perusteet digitaalisen sisällön myynnissä

- Peruuttamisaika on 14 päivää sopimuksesta. Digitaalisen sisällön ja sähköisesti toimitettavien palveluiden osalta aika lasketaan sopimuksentekohetkestä (Minilex: https://www.minilex.fi/node/107319 , hakutulos).
- Digitaalinen sisältö on kuluttajansuojalain 5 a luvussa. KKV:n webinaarin mukaan se on tietoa, joka tuotetaan ja toimitetaan digitaalisessa muodossa (https://www.kkv.fi/uploads/sites/2/kuluttajansuojalain-uusi-5-a-luku_webinaari_13092022.pdf , hakutulos).
- Peruuttamisoikeus voi lakata sähköisen toimituksen alettua, mutta vain jos kuluttaja on nimenomaisesti suostunut toimitukseen ja hyväksynyt oikeuden menetyksen, ja myyjä on vahvistanut sen. Ilman näitä edellytyksiä oikeus säilyy ja kuluttaja voi peruuttaa eikä maksa jo toimitetusta sisällöstä. Viitteet: kuluttajansuojalain 6 luku 14, 16 ja 24 § (Minilex, sama lähde, hakutulos). Käytännön muotoilu: kaksi erillistä rastia ennen ostoa, ja vahvistusviesti (Inference).
- Ennen sopimusta annettavat tiedot ja peruuttamisohjeen malli tulevat EU:n kuluttajaoikeusdirektiivistä ja kuluttajansuojalain 6 luvusta (Edilex-kommentti, https://www.edilex.fi/uutiset/96542 , hakutulos). Tarkkaa tietolistaa en lukenut (Gap).
- KKV:n digitaalisen sisällön sivu on löytynyt: https://www.kkv.fi/en/consumer-affairs/digital-content-and-services/ . Sisältöä en lukenut (Gap).

## 6. Somemarkkinoinnin merkintä Suomessa

- Keskuskauppakamarin vaikuttajamarkkinointisuositus 2026 sanoo, että kaikki vaikuttajamarkkinointi, myös oman tuotteen markkinointi, on suunniteltava niin, että se on heti tunnistettavissa markkinoinniksi (https://kauppakamari.fi/wp-content/uploads/2026/02/Vaikuttajamarkkinointisuositus_2026_25.2.2026.pdf , hakutulos). Tämä on suositus, ei KKV:n oma teksti.
- KKV:n mukaan yrityksen omalla tilillä tehty julkaisu on lähtökohtaisesti markkinointia. Mainosmerkintää ei tarvita, jos julkaisun tarkoitus ei ole markkinoida tuotetta tai palvelua (https://www.yrittajat.fi/uutiset/mainostitko-yritystasi-henkilokohtaisella-sometililla-tata-viranomaisen-ohjetta-et-ehka-tiennyt/ , hakutulos, Yrittäjät referoi KKV:ta).
- Merkitsemättä jättäminen ei automaattisesti ole laitonta, mutta epäselvissä tapauksissa "mainos"-merkintä auttaa (sama Yrittäjät-lähde).
- Sanat "vastaanotettu" tai "PR" eivät yksin kerro markkinointitarkoituksesta (sama lähde).
- KKV:n vaikuttajamarkkinointisivu on löytynyt englanniksi: https://kkv.fi/en/decisions-and-publications/publications/consumer-ombudsmans-guidelines/by-subject/influencer-marketing-in-social-media . Sisältöä en lukenut, joten kohdat tässä perustuvat sekundäärilähteisiin (unverified).
- Inference: Omaa tuotetta koskeva julkaisu on lähes aina sellainen, jonka tarkoitus on markkinoida tuotetta, joten merkintä "mainos" on turvallisin oletus, vaikka lähteen mukaan merkintää ei aina vaadita. Tämä ei ole lähteen väite. Tarkista KKV:n ohjeesta ennen julkaisua.

## Mitä omistajan pitää hyväksyä

- Merchant of record -tilin tai maksunvälittäjän avaaminen (Paddle, Lemon Squeezy, Stripe, Paytrail): vaatii yritystietoja ja tilin luomisen. Lemon Squeezyn tilanne tarkistettava ensin (ks. kohta 2).
- App store -tilin avaaminen: Google Play 25 USD kertaluonteisesti. Applen kehittäjätili 99 USD vuodessa (checkerin avaama sivu, ks. kohta 3).
- Hostingtilin avaaminen ja maksullisen tason valinta (Vercel Pro, jos käytetään Vercelia kaupallisesti).
- Alv-rekisteröinti tai OSS-ilmoittautuminen Verohallintoon, jos valitaan oma alv-hoito EU-myynnille.
- Kuluttajaehtojen ja peruuttamisoikeuden tekstin julkaiseminen sekä ostoprosessin rastit.
- Hinnoittelupäätös, myös siitä, onko hinta verollinen vai veroton.
- AI-API-avaimen luominen ja laskutustiedon antaminen.
- Jokainen julkinen somepostaus tai mainos, myös sisältö, joka mainitsee tuotteen.

## Sources
1. Verohallinto, Tele-, lähetys- ja sähköisten palvelujen arvonlisäverotus, https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ (accessed 2026-12-15, hakutulos, sivu ei avautunut)
2. Verohallinto, Arvonlisäveron erityisjärjestelmät (OSS), https://www.vero.fi/yritykset-ja-yhteisot/verot-ja-maksut/arvonlisaverotus/ulkomaankauppa/arvonlis%C3%A4veron-erityisj%C3%A4rjestelm%C3%A4t-onestopshop/ (accessed 2026-12-15, hakutulos, sivu ei avautunut)
3. Verohallinto, Sähköiset palvelut arvonlisäverotuksessa, https://vero.fi/yritykset-ja-yhteisot/yritystoiminta/uusi-yritys/kasvuyritykset/sahkoiset-palvelut-arvonlisaverotuksessa/ (accessed 2026-12-15, hakutulos)
4. Verohallinto, ViDA-uudistus, https://vero.fi/tietoa-verohallinnosta/uutishuone/verotuksen_muutoksia/digiajan-lainsäädäntöpaketti-vida-nykyaikaistaa-arvonlisäverotusta/ (accessed 2026-12-15, hakutulos)
5. Edilex, HE 78/2026, https://www.edilex.fi/he/20260078 (accessed 2026-12-15, hakutulos)
6. TechCrunch, Stripe acquires Lemon Squeezy, https://techcrunch.com/2024/07/26/stripe-acquires-payment-processing-startup-lemon-squeezy/ (accessed 2026-12-15, hakutulos)
7. Paddle, pricing, https://www.paddle.com/pricing (accessed 2026-12-15, hakutulos, sivu ei avautunut)
8. CheckoutPage, Paddle pricing 2026, https://checkoutpage.com/blog/paddle-pricing (accessed 2026-12-15, hakutulos, kolmannen osapuolen blogi)
9. Payhip, vertailutaulukko, https://payhip.com/blog/?p=5070 (accessed 2026-12-15, hakutulos, kilpailijan lähde)
10. Stripe, pricing Finland, https://stripe.com/en-fi/payments/pricing (accessed 2026-12-15, hakutulos, hintaa ei nähty)
11. WooCommerce, WooCommerce Payments fees, https://woocommerce.com/document/woocommerce-payments/fees-and-debits/fees/ (accessed 2026-12-15, hakutulos, kolmannen osapuolen dokumentaatio)
12. Paytrail, pricing, https://www.paytrail.com/en/pricing (accessed 2026-12-15, hakutulos, sivu ei avautunut)
13. Apple Newsroom, App Store Small Business Program, https://apple.com/newsroom/2020/11/apple-announces-app-store-small-business-program (accessed 2026-12-15, hakutulos, vuoden 2020 ilmoitus)
14. Apple Developer, ilmoittautuminen ja uutinen, https://developer.apple.com/news/?id=6lyxewwp (accessed 2026-12-15, hakutulos)
15. Apple Developer Program, enrollment (99 USD / vuosi), https://developer.apple.com/programs/enroll/ (accessed 2026-12-15, avattu checkerin toimesta, ks. 1b-kaytannot.check.md)
16. Google Play Console Help, palvelumaksut ja rekisteröintimaksu, https://support.google.com/googleplay/android-developer/answer/112622 (accessed 2026-12-15, hakutulos)
17. Android Developers Blog, evolving business model, https://android-developers.googleblog.com/2021/10/evolving-business-model.html?m=0 (accessed 2026-12-15, hakutulos)
18. Vercel, Fair Use Guidelines, https://vercel.com/docs/limits/fair-use-guidelines (accessed 2026-12-15, hakutulos)
19. Vercel, Hobby plan, https://vercel.com/docs/plans/hobby (accessed 2026-12-15, hakutulos)
20. Netlify, pricing, https://netlify.com/pricing (accessed 2026-12-15, hakutulos)
21. Netlify, Free plan blog, https://www.netlify.com/blog/introducing-netlify-free-plan (accessed 2026-12-15, hakutulos, yhtiön oma kuvaus)
22. Netlify, credit-based plans, https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/ (accessed 2026-12-15, hakutulos)
23. Cloudflare, Pages limits, https://developers.cloudflare.com/pages/platform/limits (accessed 2026-12-15, hakutulos)
24. Cloudflare Pages, tuotesivu (kaupallinen käyttö ilmaisella tasolla, ei avattu, hakutulos) https://www.cloudflare.com/products/pages (accessed 2026-12-15, hakutulos)
25. Supabase, Project pausing, https://supabase.com/docs/guides/platform/free-project-pausing (accessed 2026-12-15, hakutulos)
26. Supabase changelog, 0.5 GB, https://supabase.com/changelog/33121-relaxing-database-size-limit-on-free-plan-0-5-gb-database-size-per-project (accessed 2026-12-15, hakutulos)
27. Anthropic, API pricing, https://platform.claude.com/docs/en/about-claude/pricing (accessed 2026-12-15, hakutulos)
28. Minilex, peruuttaminen ja digitaalinen sisältö, https://www.minilex.fi/node/107319 (accessed 2026-12-15, hakutulos)
29. KKV, Kuluttajansuojalain uusi 5 a luku, webinaari 13.9.2022, https://www.kkv.fi/uploads/sites/2/kuluttajansuojalain-uusi-5-a-luku_webinaari_13092022.pdf (accessed 2026-12-15, hakutulos)
30. Edilex, uutinen 96542 (kommentti), https://www.edilex.fi/uutiset/96542 (accessed 2026-12-15, hakutulos)
31. KKV, Digital content and services, https://www.kkv.fi/en/consumer-affairs/digital-content-and-services/ (accessed 2026-12-15, löytyi hauissa, ei luettu)
32. Keskuskauppakamari, Vaikuttajamarkkinointisuositus 2026, https://kauppakamari.fi/wp-content/uploads/2026/02/Vaikuttajamarkkinointisuositus_2026_25.2.2026.pdf (accessed 2026-12-15, hakutulos)
33. Yrittäjät, Mainostitko yritystäsi henkilökohtaisella sometilillä, https://www.yrittajat.fi/uutiset/mainostitko-yritystasi-henkilokohtaisella-sometililla-tata-viranomaisen-ohjetta-et-ehka-tiennyt/ (accessed 2026-12-15, hakutulos)
34. KKV, Influencer marketing in social media, https://kkv.fi/en/decisions-and-publications/publications/consumer-ombudsmans-guidelines/by-subject/influencer-marketing-in-social-media (accessed 2026-12-15, löytyi hauissa, ei luettu)
35. Lemon Squeezy, fees (docs), https://docs.lemonsqueezy.com/help/getting-started/fees (accessed 2026-12-15, löytyi hauissa, ei avattu)
36. CheckoutPage, Lemon Squeezy fee calculator ja shutdown-banneri, https://checkoutpage.com/tools/lemon-squeezy-fee-calculator (accessed 2026-12-15, hakutulos, kolmannen osapuolen, vahvistamaton)
37. Canva, Using Canva to create products for sale, https://canva.com/help/using-canva-to-create-products-for-sale/ (accessed 2026-12-15, hakutulos; käytetty kohdassa 1b-vaihtoehdot.md)

## Gaps
- vero.fi, paytrail.com, paddle.com ja Lemon Squeezyn docs-sivu eivät avautuneet (DNS-virhe tai ei avattu). Verohallinnon, Paytrailin, Paddlen ja Lemon Squeezyn väitteet perustuvat hakutulosten katkelmiin. Pitää tarkistaa, kun pääsy on.
- Lemon Squeezyn hinta (5 % + 0,50 USD) ja lisät eivät vahvistuneet omalta sivulta. Lemon Squeezyn sulkeutuminen 31.3.2027 ja uusien rekisteröintien päättyminen 16.11.2026 ovat yhden kolmannen osapuolen bannerin väitteitä, vahvistamatta (unverified).
- Paddlen kansainvälisen 1,5 %:n lisän olemassaolo ratkaisematta.
- Gumroad ja Stripe Tax tutkimatta.
- Stripen virallinen Suomen-kortti-hinta ei vahvistunut omalta sivulta.
- Paytrailin listahinnat ja Omnichannel-paketin kuukausihinta eivät vahvistuneet.
- Applen Small Business Programin 1 miljoonan dollarin raja ja 15 % eivät vahvistuneet nykyisistä Applen sivuista.
- Google Playn palvelumaksutaulukko on ristiriitainen: vanha 15 % / 30 % ja uudempi 10 % + 5 % laskutusmaksu hakutuloksissa, eikä kumpaakaan ole vahvistettu Google Playn omalta sivulta.
- Cloudflare Pagesin kaupallinen käyttö ilmaisella tasolla on vain kolmannen osapuolen blogien varassa. Cloudflaren oma käyttöehto ei avautunut.
- Supabasen kaupallinen käyttö ilmaisella tasolla ei vahvistunut. Maksullisten tasojen hinnat eivät tulleet esiin.
- Netlifyn virallinen käyttöehto ja huhtikuun 2026 hinnastomuutos eivät vahvistuneet. Blogi on yhtiön oma kuvaus.
- Anthropicin hintaluvut olivat ristiriitaisia. Ei lukuja.
- HE 78/2026:n hyväksymistila ei selvinnyt.
- Suomen alv-rekisteröinnin alaraja ei selvinnyt.
- Kuluttajaneuvonta.fi-sivu ei löytynyt haulla. Kuluttajansuojalain 6 luvun tarkka teksti (Finlex) ja ennen sopimusta annettavien tietojen lista eivät luettu.
- KKV:n vaikuttajamarkkinointisivu ja digitaalisen sisällön sivu eivät luettu.
- Tämä työ ei kata tuoteideoita eikä kilpailijahintoja.

## Korjaukset kierros 2
- Kohta 2: poistettu ristiriita "kumpikaan ei ole kuukausimaksu-pohjainen". Paddle ja Paytrail kuvataan erikseen omilla riveillään.
- Kohta 2 (Paddle): valuutta lisätty (0,50 USD). Esimerkin 10 % todettu vain kiinteäksi osaksi, yhteensä noin 15 % 5 dollarin myynnistä. Alle 10 USD tuotteiden räätälöity hinta merkitty.
- Kohta 2: 1,5 %:n kansainvälinen lisä siirretty Lemon Squeezyn lähteisiin, Paddlesta ei löytynyt lisää.
- Kohta 2: Lemon Squeezyn hinta ja lisät lisätty hakutuloksina, unverified. Lisätty varoitus lopettamisesta (yksi lähde, unverified).
- Kohta 3 (Google Play): taulukon ristiriita ratkaistu: vanha 15 % / 30 % ja uudempi 10 % + 5 % merkitty erikseen, unverified. Gaps päivitetty vastaamaan.
- Kohta 3 (Apple): lisätty 99 USD / vuosi kehittäjämaksu, lähde developer.apple.com/programs/enroll/ (avattu checkerin toimesta).
- Kohta 4 (Netlify): lähde lisätty (Netlifyn blogi, hakutulos). Blogi merkitty yhtiön omaksi kuvaukseksi. Käyttöehto unverified.
- Kohta 4 (Cloudflare): kaupallinen käyttö merkitty kolmannen osapuolen varaan, unverified, lähde lisätty.
- "(no Finnish source found)" lisätty kansainvälisiin lähdeväitteisiin: Paddle, Lemon Squeezy, Stripe, Apple, Google Play, Vercel, Netlify, Cloudflare, Supabase, Anthropic API.
- Lähteet 13 ja 14 (Apple) korjattu: https lisätty ja rooli selvennetty. Lisätty Apple-kehittäjämaksun lähde (15).
- Kohta 6: Inference pehmennetty. Lähteen mukaan merkintää ei aina vaadita, ja tämä on nyt erotettu omaksi päätelmäksi.
- Kohta 1: lisätty huomio, että 10 000 euron raja koskee lähteen mukaan myyjää, jolla on sijoittautuminen yhteen jäsenmaahan (Inference, ei varmennettu).
- Mitä omistajan pitää hyväksyä -osio: Apple 99 USD ja Lemon Squeezyn tilanne lisätty.
