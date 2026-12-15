# Tuote-5k, vaihe 1b, askel 2: käytännön vaatimukset itsepalvelu-digituotteelle Suomesta

Päivätty: 2026-12-15. Tehty yhdellä workerkierroksella, enintään 15 verkkohakua. Verohallinnon sivut (vero.fi) ja Paytrailin hinnasto eivät avautuneet tästä ympäristöstä (DNS-virhe), joten niiden väitteet perustuvat hakutulosten katkelmiin. Ne on merkitty niin.

Lyhyesti: EU-kuluttajamyynti kannattaa hoitaa merchant of record -palvelun kautta, koska sen jälkeen VAT ei jää omistajalle. Vercelin ilmainen taso ei salli kaupallista käyttöä. Google Playn rekisteröinti maksaa 25 USD kertaluonteisesti, ja Applen vuosimaksu on vahvistamatta. Kuluttajan peruuttamisoikeuden menetys edellyttää nimenomaista suostumusta ja vahvistusta.

## 1. Arvonlisävero digitaalisista palveluista

Suomalaiset kuluttajat:
- Sähköisten palvelujen verotus Suomessa: Verohallinnon ohjeen mukaan sovellettava verokanta on 25,5 %. Vanhempi ohje mainitsee 24 %, joten lähteet ovat ristiriidassa, ja uudempi luku on todennäköisesti oikea (Inference). Lähde: https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ (hakutulos, sivu ei avautunut).
- Verohallinnon mukaan sähköiset palvelut verotetaan ostajan sijoittautumismaassa, ja ratkaisevaa ei ole se, onko ostaja kuluttaja vai yritys (sama lähde).
- Käytännössä: kuluttajahinnat sisältävät 25,5 % veron. Jos myyt suomalaisille kuluttajille itse, pitää laskuttaa suomalainen alv ja hoitaa ilmoitukset (Inference).

Muut EU-maiden kuluttajat:
- Verotus tapahtuu kuluttajan kotimaassa. Myyjän on joko rekisteröidyttävä alv-velvolliseksi jokaisessa maassa tai käytettävä OSS-erityisjärjestelmää (https://vero.fi/syventavat-vero-ohjeet/ohje-hakusivu/48503/tele--l%C3%A4hetys--ja-s%C3%A4hk%C3%B6isten--palvelujen-arvonlis%C3%A4verotus/ ja https://vero.fi/yritykset-ja-yhteisot/yritystoiminta/uusi-yritys/kasvuyritykset/sahkoiset-palvelut-arvonlisaverotuksessa/).
- Raja: vuotuinen arvonlisäverotta laskettu EU-laajuinen liikevaihto tele-, lähetys- ja sähköisistä palveluista ja etämyynnistä on enintään 10 000 euroa, ja raja ei ylittynyt edellisenä vuonna. Tällöin voi verottaa suomalaisella alvilla. Ylitys vaatii kohdemaan alvin. Lähde: https://www.vero.fi/yritykset-ja-yhteisot/verot-ja-maksut/arvonlisaverotus/ulkomaankauppa/arvonlis%C3%A4veron-erityisj%C3%A4rjestelm%C3%A4t-onestopshop/ (hakutulos, sivu ei avautunut). Raja-arvo lasketaan palveluista vuodesta 2021 alkaen (sama lähde).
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

- Paddle: listahinta 5 % + 50 senttiä per checkout-tapahtuma, ei kuukausimaksua. Paddle kertoo hoitavansa maksut, verot, petokset, takaisinveloitukset ja tilausten hallinnan. Lähteet: https://www.paddle.com/pricing (hakutulos, sivu ei avautunut) ja https://checkoutpage.com/blog/paddle-pricing (kolmannen osapuolen blogi). Lähteet ovat ristiriitaisia siitä, lisääkö Paddle ulkomaisille maksuille 1,5 %:n lisän. Tätä en voinut ratkaista (unverified). Kiinteä 50 senttiä on iso osa pienistä hinnoista, esimerkiksi noin 10 % 5 dollarin myynnistä (sama blogi).
- Lemon Squeezy: Stripe osti yhtiön heinäkuussa 2024. Lähde: https://techcrunch.com/2024/07/26/stripe-acquires-payment-processing-startup-lemon-squeezy/ . Omistaja on siis Stripe, ellei sitä ole myyty sen jälkeen (tarkistamatta). Yhtiö laskee ja maksaa globaalin myyntiveron digitaalituotteille (hakutulos, TechCrunch). Hinta: 5 % + 50 senttiä ei vahvistunut Lemon Squeezyn omalta sivulta. Lähde on Payhipin vertailutaulukko, joka on kilpailijan esittämä (https://payhip.com/blog/?p=5070). Yhden lähteen mukaan kansainvälisistä pankkimaksuista peritään 1 % (unverified).
- Gumroad: ei tutkittu (Gap).

Tavalliset maksunvälittäjät:

- Stripe: kortti-hinta Euroopassa 1,5 % + 0,25 € (WooCommerce-dokumentaatio, https://woocommerce.com/document/woocommerce-payments/fees-and-debits/fees/). Stripen oma Suomen-sivu ei näyttänyt tätä hintaa hakutuloksessa (https://stripe.com/en-fi/payments/pricing). Eri lähde antaa 1,4 % + 0,25 € (laskuri-sivu, ei virallinen). Stripe ei hoida EU-alvia automaattisesti ilman erillistä palvelua (Inference). Stripe Tax -palvelun hinta tutkimatta (Gap).
- Paytrail: suomalainen maksunvälittäjä. Hakutuloksen mukaan sivu kertoo PayPal-maksujen olevan erillisiä, uusille asiakkaille on yksi kuukausi ilman kuukausimaksua, ja Omnichannel-paketissa on 24 kuukauden sitoutumisaika. Listahintoja ei saatu (https://www.paytrail.com/en/pricing, sivu ei avautunut). Paytrail ei hoida EU-alvia MoR-tavalla (Inference, ei lähdettä).

Yhteenveto: MoR-palvelu hoitaa EU-alvin ja on prosentuaalisesti kalliimpi. Pelkkä maksunvälittäjä ei hoida alvia, ja sen kanssa myyjä vastaa itse veroista (Inference). Kumpikaan ei ole kuukausimaksu-pohjainen listahinnan mukaan (Paddle, ei kuukausimaksua; Paytrail, ilmaisjakso). Tämä pitää varmistaa suoraan palvelun hinnastosta.

## 3. App storet

Apple App Store:
- Small Business Program: 15 % provisio, kun tuotot ovat enintään 1 miljoona USD vuodessa. Tämä perustuu vuoden 2020 Applen ilmoitukseen (https://apple.com/newsroom/2020/11/apple-announces-app-store-small-business-program ) ja hakutulokseen. Nykyinen ehto ei varmistunut (unverified). Applen ilmoittautumissivu puhuu 15 %:sta enimmäkseen digitaalisille tuotteille (https://developer.apple.com/news/?id=6lyxewwp).
- Vuosittainen kehittäjämaksu: en löytänyt lähdettä. Tieto on (unverified). Pidä sitä ennakkoon.

Google Play:
- Kertamaksu: 25 USD rekisteröintimaksu (https://support.google.com/googleplay/android-developer/answer/112622, hakutulos).
- Palvelumaksu digitaalisista tuotteista ja palveluista: 15 % ensimmäisistä 1 miljoonasta USD:sta vuodessa, sen yli 30 % (sama lähde). Tilaukset 15 % (https://android-developers.googleblog.com/2021/10/evolving-business-model.html?m=0 ).
- Google ei ole vuosimaksu. Mutta 25 USD on maksu, joka rikkoo 0 euron budjetin, ellei sitä makseta myynnistä.

Huomio: App storen käyttö vaatii tilin ja usein maksuja (omistajan hyväksyntä). Verkkosovellus välttää storen provision, mutta vaatii oman maksuratkaisun (Inference).

## 4. Ilmainen hosting ja käyttökustannukset

Vercel:
- Hobby-taso on vain henkilökohtaiseen, ei-kaupalliseen käyttöön. Kaupallinen käyttö vaatii Pro- tai Enterprise-tason. Lähde: https://vercel.com/docs/limits/fair-use-guidelines ja https://vercel.com/docs/plans/hobby (hakutulokset). Tämän takia Vercelin ilmainen taso ei sovi myytävälle palvelulle.

Netlify:
- Free-taso: 300 krediittiä kuukaudessa, 0 $ (https://netlify.com/pricing hakutulos). Krediitit eivät siirry seuraavaan kuukauteen. Kun raja tulee vastaan, odotetaan tai päivitetään maksulliseen.
- Kaupallinen käyttö: Netlifyn blogi sanoo Free-tasolla voi julkaista kaupallisia projekteja (https://netlify.com/blog/introducing-netlify-free-plan). Lisäksi 2026-vertailu tukee tätä. Virallista käyttöehtoa ei tarkistettu (unverified).

Cloudflare Pages:
- Ilmainen taso: 500 buildia kuukaudessa, 20 minuutin build-aikaraja, yksi build kerrallaan, 20 000 tiedostoa per sivusto (https://developers.cloudflare.com/pages/platform/limits , hakutulos).
- Kaupallinen käyttö ilmaisella tasolla: ei vahvistunut (Gap).

Supabase:
- Ilmainen taso: enintään kaksi aktiivista ilmaista projektia. Projekti voidaan pysäyttää, jos tietokantatoiminta on vähäistä viikon ajan. Palautusaika 90 päivää nykydokumentaation mukaan (https://supabase.com/docs/guides/platform/free-project-pausing , hakutulos). Tietokannan koko 0,5 Gt per projekti (https://supabase.com/changelog/33121-relaxing-database-size-limit-on-free-plan-0-5-gb-database-size-per-project , hakutulos). Pro-projekteja ei pysäytetä epäaktiivisuuden takia (sama hakutulos).
- Kaupallinen käyttö ilmaisella tasolla: ei tarkistettu (Gap).

AI-API:
- Kustannus skaalautuu käytön mukaan: hinta määräytyy tokeneiden mukaan, ja syöte ja tuotos hinnoitellaan erikseen. Virallinen hinnasto: https://platform.claude.com/docs/en/about-claude/pricing (hakutulos). Hakutulosten yksittäiset hintaluvut olivat ristiriitaisia, joten en anna lukuja (unverified).

## 5. Kuluttajansuojan perusteet digitaalisen sisällön myynnissä

- Peruuttamisaika on 14 päivää sopimuksesta. Digitaalisen sisällön ja sähköisesti toimitettavien palveluiden osalta aika lasketaan sopimuksentekohetkestä (Minilex: https://www.minilex.fi/node/107319 , hakutulos).
- Digitaalinen sisältö on kuluttajansuojalain 5 a luvussa. KKV:n webinaarin mukaan se on tietoa, joka tuotetaan ja toimitetaan digitaalisessa muodossa (https://www.kkv.fi/uploads/sites/2/kuluttajansuojalain-uusi-5-a-luku_webinaari_13092022.pdf , hakutulos).
- Peruuttamisoikeus voi lakata sähköisen toimituksen alettua, mutta vain jos kuluttaja on nimenomaisesti suostunut toimitukseen ja hyväksynyt oikeuden menetyksen, ja myyjä on vahvistanut sen. Ilman näitä edellytyksiä oikeus säilyy ja kuluttaja voi peruuttaa eikä maksa jo toimitetusta sisällöstä. Viitteet: kuluttajansuojalain 6 luku 14, 16 ja 24 § (Minilex, sama lähde). Käytännön muotoilu: kaksi erillistä rastia ennen ostoa, ja vahvistusviesti (Inference).
- Ennen sopimusta annettavat tiedot ja peruuttamisohjeen malli tulevat EU:n kuluttajaoikeusdirektiivistä ja kuluttajansuojalain 6 luvusta (Edilex-kommentti, https://www.edilex.fi/uutiset/96542 , hakutulos). Tarkkaa tietolistaa en lukenut (Gap).
- KKV:n digitaalisen sisällön sivu on löytynyt: https://www.kkv.fi/en/consumer-affairs/digital-content-and-services/ . Sisältöä en lukenut (Gap).

## 6. Somemarkkinoinnin merkintä Suomessa

- Keskuskauppakamarin vaikuttajamarkkinointisuositus 2026 sanoo, että kaikki vaikuttajamarkkinointi, myös oman tuotteen markkinointi, on suunniteltava niin, että se on heti tunnistettavissa markkinoinniksi (https://kauppakamari.fi/wp-content/uploads/2026/02/Vaikuttajamarkkinointisuositus_2026_25.2.2026.pdf , hakutulos). Tämä on suositus, ei KKV:n oma teksti.
- KKV:n mukaan yrityksen omalla tilillä tehty julkaisu on lähtökohtaisesti markkinointia. Mainosmerkintää ei tarvita, jos julkaisun tarkoitus ei ole markkinoida tuotetta tai palvelua (https://www.yrittajat.fi/uutiset/mainostitko-yritystasi-henkilokohtaisella-sometililla-tata-viranomaisen-ohjetta-et-ehka-tiennyt/ , hakutulos, Yrittäjät referoi KKV:ta).
- Merkitsemättä jättäminen ei automaattisesti ole laitonta, mutta epäselvissä tapauksissa "mainos"-merkintä auttaa (sama Yrittäjät-lähde).
- Sanat "vastaanotettu" tai "PR" eivät yksin kerro markkinointitarkoituksesta (sama lähde).
- KKV:n vaikuttajamarkkinointisivu on löytynyt englanniksi: https://kkv.fi/en/decisions-and-publications/publications/consumer-ombudsmans-guidelines/by-subject/influencer-marketing-in-social-media . Sisältöä en lukenut, joten kohdat tässä perustuvat sekundäärilähteisiin (unverified).
- Inference: Oman tuotteen julkaisu sekä yrityksen että perustajan henkilökohtaiselta tililtä on markkinointia. Merkitse se "mainos" tai vastaavasti, sillä perustajan oma tili on sama asia kuin yrityksen markkinointi, kun tuote on yrityksen.

## Mitä omistajan pitää hyväksyä

- Merchant of record -tilin tai maksunvälittäjän avaaminen (Paddle, Lemon Squeezy, Stripe, Paytrail): vaatii yritystietoja ja tilin luomisen.
- App store -tilin avaaminen: Google Play 25 USD kertaluonteisesti, Applen vuosimaksu vahvistamatta.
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
13. Apple Newsroom, App Store Small Business Program, https://apple.com/newsroom/2020/11/apple-announces-app-store-small-business-program (accessed 2026-12-15, hakutulos)
14. Apple Developer, ilmoittautuminen, https://developer.apple.com/news/?id=6lyxewwp (accessed 2026-12-15, hakutulos)
15. Google Play Console Help, palvelumaksut, https://support.google.com/googleplay/android-developer/answer/112622 (accessed 2026-12-15, hakutulos)
16. Android Developers Blog, evolving business model, https://android-developers.googleblog.com/2021/10/evolving-business-model.html?m=0 (accessed 2026-12-15, hakutulos)
17. Vercel, Fair Use Guidelines, https://vercel.com/docs/limits/fair-use-guidelines (accessed 2026-12-15, hakutulos)
18. Vercel, Hobby plan, https://vercel.com/docs/plans/hobby (accessed 2026-12-15, hakutulos)
19. Netlify, pricing, https://netlify.com/pricing (accessed 2026-12-15, hakutulos)
20. Netlify, credit-based plans, https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/ (accessed 2026-12-15, hakutulos)
21. Netlify, Free plan blog, https://netlify.com/blog/introducing-netlify-free-plan (accessed 2026-12-15, hakutulos)
22. Cloudflare, Pages limits, https://developers.cloudflare.com/pages/platform/limits (accessed 2026-12-15, hakutulos)
23. Supabase, Project pausing, https://supabase.com/docs/guides/platform/free-project-pausing (accessed 2026-12-15, hakutulos)
24. Supabase changelog, 0.5 GB, https://supabase.com/changelog/33121-relaxing-database-size-limit-on-free-plan-0-5-gb-database-size-per-project (accessed 2026-12-15, hakutulos)
25. Anthropic, API pricing, https://platform.claude.com/docs/en/about-claude/pricing (accessed 2026-12-15, hakutulos)
26. Minilex, peruuttaminen ja digitaalinen sisältö, https://www.minilex.fi/node/107319 (accessed 2026-12-15, hakutulos)
27. KKV, Kuluttajansuojalain uusi 5 a luku, webinaari 13.9.2022, https://www.kkv.fi/uploads/sites/2/kuluttajansuojalain-uusi-5-a-luku_webinaari_13092022.pdf (accessed 2026-12-15, hakutulos)
28. Edilex, uutinen 96542 (kommentti), https://www.edilex.fi/uutiset/96542 (accessed 2026-12-15, hakutulos)
29. KKV, Digital content and services, https://www.kkv.fi/en/consumer-affairs/digital-content-and-services/ (accessed 2026-12-15, löytyi hauissa, ei luettu)
30. Keskuskauppakamari, Vaikuttajamarkkinointisuositus 2026, https://kauppakamari.fi/wp-content/uploads/2026/02/Vaikuttajamarkkinointisuositus_2026_25.2.2026.pdf (accessed 2026-12-15, hakutulos)
31. Yrittäjät, Mainostitko yritystäsi henkilökohtaisella sometilillä, https://www.yrittajat.fi/uutiset/mainostitko-yritystasi-henkilokohtaisella-sometililla-tata-viranomaisen-ohjetta-et-ehka-tiennyt/ (accessed 2026-12-15, hakutulos)
32. KKV, Influencer marketing in social media, https://kkv.fi/en/decisions-and-publications/publications/consumer-ombudsmans-guidelines/by-subject/influencer-marketing-in-social-media (accessed 2026-12-15, löytyi hauissa, ei luettu)

## Gaps
- vero.fi ja paytrail.com eivät avautuneet (DNS-virhe). Verohallinnon ja Paytrailin väitteet perustuvat hakutulosten katkelmiin. Pitää tarkistaa, kun pääsy on.
- Paddlen kansainvälisen 1,5 %:n lisän olemassaolo ratkaisematta.
- Lemon Squeezyn oma hinta ei vahvistunut. Omistajuus tarkistettu vain vuoden 2024 uutisesta, nykyinen tilanne tarkistamatta.
- Gumroad ja Stripe Tax tutkimatta.
- Stripen virallinen Suomen-kortti-hinta ei vahvistunut omalta sivulta.
- Paytrailin listahinnat ja kuukausimaksu eivät vahvistuneet.
- Applen vuosittainen kehittäjämaksu ei vahvistunut. Small Business Programin 1 miljoonan dollarin raja ja 15 % eivät vahvistuneet nykyisistä Applen sivuista.
- Google Playn nykyinen palvelumaksutaulukko (15 %/20 % uusissa asennuksissa) ei ole selvä.
- Cloudflare Pagesin ja Supabasen kaupallinen käyttö ilmaisella tasolla ei vahvistunut. Maksullisten tasojen hinnat eivät tulleet esiin.
- Netlifyn käyttöehdot ja huhtikuun 2026 hinnastomuutos eivät vahvistuneet.
- Anthropicin hintaluvut olivat ristiriitaisia. Ei lukuja.
- HE 78/2026:n hyväksymistila ei selvinnyt.
- Suomen alv-rekisteröinnin alaraja ei selvinnyt.
- Kuluttajaneuvonta.fi-sivu ei löytynyt haulla. Kuluttajansuojalain 6 luvun tarkka teksti (Finlex) ja ennen sopimusta annettavien tietojen lista eivät luettu.
- KKV:n vaikuttajamarkkinointisivu ja digitaalisen sisällön sivu eivät luettu.
- Tämä työ ei kata tuoteideoita eikä kilpailijahintoja.
