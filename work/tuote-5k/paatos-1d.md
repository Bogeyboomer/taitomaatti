# Päätössivu: tuote-5k, vaihe 1d (globaali tuote)

Päätös: Mikä globaali tuote testataan, ja missä järjestyksessä?

Suositus: Testaa englanninkielinen pikseligrafiikkapaketti peliä tekeville itch.io-kauppapaikassa, mutta käännä järjestys toisin päin. Agentit tekevät ensin yhden valmiin paketin täällä, ja sinä katsot, näyttääkö se myytävältä. Vasta jos näyttää, teet itch.io:ssa tunnistautumisen ja verotietojen vahvistuksen. Tällä tavalla et tee mitään käsin ennen kuin tiedät, mitä myydään. 5 000 €/kk tavoite ei ole tämänkään tuotteen kohdalla realistinen. Testi kertoo vain, ostaako kukaan.

Miksi tämä ehdokas:
- itch.io on ainoa seitsemästä kauppapaikasta, jossa oli jonkinlaista kauppapaikan omaa näyttöä kysynnästä. Sillä on oma myydyimpien asset-pakettien lista, jossa ei tosin ole myyntilukuja (hakutulos).
- Tavallisessa maksutilassa itch.io toimii myyjänä arvonlisäveron kannalta ja hoitaa EU:n arvonlisäveron (itch.io:n ohjeet, hakutulos). Vahvistusta ei voitu avata tästä ympäristöstä.
- Toiseksi tuli englanninkielinen PDF- tai taulukkopohja Gumroadissa. Sen laadun voi tarkistaa täällä varmemmin. Gumroad hoitaa EU:n arvonlisäveron, ja myyjä voi valita "ei palautuksia" (Gumroadin ohjeet, hakutulos). Kysynnästä ei kuitenkaan löytynyt mitään näyttöä, ja ilmaisia pohjia on paljon. Siksi se on varavaihtoehto.
- Pikseligrafiikan heikkous on se, että agentit voivat tarkistaa koon, värimäärän ja tiedostot koodilla, mutta eivät sitä, haluaako ostaja paketin. Siksi ehdotan, että katsot paketin itse ennen kuin teet mitään käsin.

Laskelma: Paketin hinta olisi 10 dollaria eli noin 9,21 € (EKP:n kurssi 1,0855 10.12.2026, hakutulos). 5 000 €/kk vaatisi noin 543 myyntiä kuukaudessa eli noin 18 päivässä. Tähän ei ole mitään näyttöä.

Näyttö ja tarkistukset:
- 1d-vaihtoehdot.md ja 1d-kaytannot.md. Molemmat hylättiin toisella tarkistuskierroksella. Avoimet virheet ovat tiedostossa 1d-kierros2.check.md. Mikään niistä ei muuta tätä suositusta, mutta osa muuttaa yksityiskohtia:
  - itch.io:n oma osuus myynnistä on myyjän säädettävissä, eikä se ole kiinteä 10 %.
  - Gumroadin vähimmäismaksusumma on epäselvä (10 $ tai 100 $).
  - Udemyn osuudet on laskettu väärin päin (Udemy ei ole kärjessä).
  - Kahden muun ehdokkaan myyntimäärät ovat yhden kappaleen pielessä.
  - Kärkiehdokkaiden kyllä-merkinnät nojaavat osin kolmannen osapuolen lähteisiin.

Kustannus: 0 €. itch.io:n tili, sen lataustyökalu ja ilmainen piirtotyökalu ovat ilmaisia, mutta niiden lisenssejä ei ole tarkistettu. Foorumiviestin mukaan verotietojen tarkistus voi maksaa 3 $, joka vähennetään myynneistä. Tätä ei ole vahvistettu. Paketin tekeminen vaatii koodin ajamista. Worker-agentti ei voi ajaa koodia, joten käytän siihen koodia ajavaa apuagenttia tai teen sen itse. Tämä mahtuu nykyiseen käytäntöön ilman lisäkuluja.

Peruttavuus: Kyllä. Paketti tehdään ensin vain tänne, ja tilin voi sulkea.

Varmuus: 0,05 sille, että 5 000 €/kk toteutuu 15.6.2027 mennessä. Arvio on oma. 543 myyntiä kuukaudessa uudelta tekijältä ilman mainontaa on hyvin epätodennäköistä. 0,5 sille, että agentit saavat tehtyä paketin, joka näyttää sinusta myytävältä. Koodilla tehty pikseligrafiikka voi jäädä tasoltaan heikoksi.

Avoimet kysymykset:
1. Hyväksytkö seuraavan vaiheen kortin: yksi pikseligrafiikkapaketti tehdään tänne ja näytetään sinulle (2 worker-kutsua, 1 checker-kutsu, 0 €)?
2. itch.io:n tekoälysääntö perustuu kolmannen osapuolen uutisiin (PC Gamer, Game Developer). Paketissa tulee olemaan selvä merkintä tekoälyn käytöstä, ja sääntö luetaan ennen julkaisua.
3. Hyväksytkö, että tavoitteena on nyt kysyntätesti (raja 10 myyntiä neljässä viikossa), eikä 5 000 €/kk tämän tuotteen kohdalla?
