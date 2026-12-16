# Pikselipaketti: spec (tuote-5k, vaihe 2d, askel 1)

Huom (lead): kohdat 3, 4 ja 6 on osin korvattu. Piirretyt laatat noudattavat tiedostoa lead-notes.md ja build.py, ja README:n lopullinen teksti on pack/README.txt.

Päivä: 2026-12-16. Tila: luonnos, ei julkaistu. Kustannus: 0 EUR. Mitään ei ole ladattu itch.io:hon eikä luotu tiliä.

Vastaus ensin: teema on ylhäältä kuvattu 16 x 16 px ruohikko- ja lampitilesetti. Siinä on 40 laattaa, 15 väriä ja läpinäkyvä tausta. Hinta 10 USD, kuten päätössivulla (/home/user/taitomaatti/work/tuote-5k/paatos-1d.md). Itch.io:n tekoälyilmoitus on pakollinen, ja se on kirjattava ennen julkaisua.

Lähdemerkinnät: "(hakutulos)" tarkoittaa hakutulosten tiivistelmää, jota ei avattu. itch.io ei ollut tavoitettavissa tästä ympäristöstä, joten kaikki itch.io-väitteet ovat hakutuloksia. Suomenkielisiä lähteitä ei löytynyt, ja se on merkitty kunkin kohdan yhteyteen. "Inference:" tarkoittaa omaa päättelyä.

---

## 1. Teema

Valinta: ylhäältä kuvattu (top-down) ruohikko, lampi, polku ja muutama koriste (RPG-maasto), 16 x 16 px.

Miksi tämä teema:
- itch.io:n top-sellers-lista asset-paketeille on suodatettu tageilla 16x16 ja tileset, ja listalla on top-down-tilesettejä (https://itch.io/game-assets/top-sellers/store/tag-16x16/tag-tileset?page=3 , hakutulos). (no Finnish source found)
- Tag-sivu top-down ja 16x16 löytyi top-sellers-näkymästä (https://itch.io/game-assets/top-sellers/store/tag-16x16/tag-top-down , hakutulos). (no Finnish source found)
- Ilmaisten ja alennettujen top-down-pakettien sivuja on useita, esimerkiksi "Topdown Legends" -sarja (https://itch.io/s/157667/topdown-legends , hakutulos) ja "Top down pixel assets bundle" (https://itch.io/s/156013/top-down-pixel-assets-bundle , hakutulos). (no Finnish source found)
- Yksi myyjä näkyy tag-listalla 4,7-5,0 tähden arvioilla, arvioiden määrä 16-71 (https://itch.io/game-assets/top-rated/store/tag-asset-pack/tag-top-down , hakutulos, tiivistelmä). Tämä kertoo kilpailusta, ei myynnistä. (no Finnish source found)

Mitä ei ole löytynyt: yhtään myyntilukua tai myynnin järjestystä. Tag-sivut on järjestetty arvostelun tai tarjouksen mukaan, eivät myynnin (hakutulos). Sen takia "suosittu" ei ole todennettu. (no Finnish source found)

Inference: top-down 16 x 16 on iso, kilpailtu kategoria. Paketti pärjää vain, jos tekniset tiedot (koko, reunat, väriraja) ovat kunnossa ja kuvat ovat selvästi luettavat pienessä koossa. Hinta 10 USD on oletus päätössivulta, ei markkinahinta.

---

## 2. Paletti

Oma paletti, ei nimettyä paletin kopiota. 15 läpinäkymätöntä väriä, lisäksi täysin läpinäkyvät pikselit (alpha 0). Yhteensä enintään 16 indeksiä.

| Indeksi | Rooli | Hex |
|---|---|---|
| P0 | ääriviiva ja varjo (outline) | #1B1A2E |
| P1 | ruoho tumma | #2E5E3A |
| P2 | ruoho keski (pohjaväri) | #4E8F4A |
| P3 | ruoho vaalea | #8CC46A |
| P4 | maa tumma (polun reuna, puun runko) | #5E3F28 |
| P5 | maa keski (polku, silta) | #8F6240 |
| P6 | hiekka vaalea (hiekka, polun kohokohta) | #D9B572 |
| P7 | vesi syvä (aaltoviiva) | #24507A |
| P8 | vesi keski (pohjaväri) | #3F86B8 |
| P9 | vesi kohokohta ja vaahtoviiva (foam) | #A6DCEB |
| P10 | kivi tumma | #565A68 |
| P11 | kivi keski | #8A8FA0 |
| P12 | kivi vaalea | #C7CBD6 |
| P13 | kukka punainen ja sienen hattu | #D9476B |
| P14 | kukka keltainen | #F2D04B |

Lähde paletille: itse tehty (Inference, ei lähdettä). Värit valittu ilman ulkoista lähdettä.

---

## 3. Laatat

Taulukko on 8 saraketta x 5 riviä. Laatan numero n sijaitsee tiedoston sheet-kuvassa sarakkeessa (n-1) mod 8 ja rivissä (n-1) div 8, pikselikoordinaatteina x = sarake x 16, y = rivi x 16. Sheet on 128 x 80 px.

Koordinaatit laatan sisällä: (0,0) on vasen yläkulma, 16 x 16 pikseliä, 0 ... 15. "Reunarengas" tarkoittaa pikselirivejä 0 ja 15 sekä sarakkeita 0 ja 15.

Yleiset säännöt:
- Ruohoalueen pikselit ovat P2, paitsi P3 ja P1 hajapisteinä. Hajapisteet eivät saa olla reunarenkaalla (x ja y välillä 1 ... 14).
- Vesi-, polku- ja kivialueet ulottuvat laatan reunaan samalta kohdalta kuin naapurilaatassa, jotta saumat täsmäävät.
- Reunan (shore) muoto lasketaan koodissa: vesialue W, ja vaahtoviiva P9 on jokainen ei-vesi-pikseli, joka on 4-naapurina vesialueen kanssa.
- Koristeet (30-36, 39, 40) ovat läpinäkyvällä taustalla. Esikatselu piirtää ne laatan 01 päälle.

### Rivi 1 (01-08): perusmaat

01. grass_fill_a: pohjaväri P2, 6 yksittäistä P3-pikseliä ja 3 P1-pikseliä sisäalueella.
02. grass_fill_b: sama pohja, eri hajapistekuvio (siirretyt pikselit, ei samoja paikkoja kuin 01).
03. grass_fill_c: pohja P2, 3 pientä P1-tuppea (2 pikseliä kukin).
04. dirt_fill: pohja P5, 8 P4-täplää, 3 P6-pikseliä.
05. water_fill_a: pohja P8, P7-aaltoviivat riveillä 4 ja 11 (x 2-6 ja 9-13), 2 P9-lyhyttä viivaa riveillä 3 ja 10.
06. water_fill_b: kuten 05, mutta aaltoviivat riveillä 7 ja 14 (x 4-8 ja 10-14).
07. stone_fill: pohja P11, kaksi viistoa P10-halkeamaa, 3 P12-kohokohtaa.
08. sand_fill: pohja P6, 6 P5-täplää.

### Rivi 2 (09-16): vesi-ruoho-reunat (suorat ja ulkonurkat)

Vesialue W kullekin tyypille:
- edge (suora reuna): W = rivit 0-4 kaikilla sarakkeilla, kun vesi on pohjoisella puolella. Muut suunnat vastaavasti.
- outer (ulkonurkka): W = yhdistetty alue kahdesta vierekkäisestä reunasta (esim. NE = rivit 0-4 ja sarakkeet 11-15).
- inner (sisänurkka): W = 6 x 6 neliö kyseisessä kulmassa (esim. NE = rivit 0-5 ja sarakkeet 10-15).

09. shore_edge_N: vesi pohjoisessa (W = rivit 0-4).
10. shore_edge_E: vesi idässä (W = sarakkeet 11-15).
11. shore_edge_S: vesi etelässä (W = rivit 11-15).
12. shore_edge_W: vesi lännessä (W = sarakkeet 0-4).
13. shore_outer_NE: vesi pohjois- ja itäreunassa.
14. shore_outer_SE: vesi etelä- ja itäreunassa.
15. shore_outer_SW: vesi etelä- ja länsireunassa.
16. shore_outer_NW: vesi pohjois- ja länsireunassa.

### Rivi 3 (17-24): sisänurkat ja polkuja

17. shore_inner_NE: vesi vain kulman 6 x 6 neliössä pohjois-itä.
18. shore_inner_SE: vesi vain kulman 6 x 6 neliössä etelä-itä.
19. shore_inner_SW: vesi vain kulman 6 x 6 neliössä etelä-länsi.
20. shore_inner_NW: vesi vain kulman 6 x 6 neliössä pohjois-länsi.
21. path_h: polku vasemmalta oikealle. Polun alue on rivit 4-11 kaikilla sarakkeilla. Reunapikseli rivit 4 ja 11 ovat P4, sisällä P5 ja 3 P6-pikseliä. Reunarenkaalla polku on P5.
22. path_v: sama pystysuunnassa (sarakkeet 4-11).
23. path_corner_NE: polku yhdistää pohjoisen ja idän (arvot: pohjoisvarsi sarakkeet 4-11 rivit 0-11, itävarsi rivit 4-11 sarakkeet 4-15).
24. path_corner_NW: polku yhdistää pohjoisen ja lännen.

### Rivi 4 (25-32): polkuja, kallio ja koristeita

25. path_corner_SE: polku yhdistää etelän ja idän.
26. path_corner_SW: polku yhdistää etelän ja lännen.
27. path_cross: polku kaikkiin neljään suuntaan.
28. cliff_face: kivi, ylin 5 riviä P10, keskiosa P11 ja 3 P12-kohokohtaa, rivi 14 P0, rivi 15 P10. Opaque.
29. stone_block: P11-neliö, P0-ääriviiva 1 px, P10-varjo oikealla ja alhaalla (2 px), P12-kohokohta vasemmassa yläkulmassa. Läpinäkyvä tausta.
30. flower_red: läpinäkyvä, varsi P1, lehdet P3, terälehdet P13 (5 pikseliä), keskus P14.
31. flower_yellow: läpinäkyvä, terälehdet P14, keskus P13.
32. tall_grass: läpinäkyvä, 4 terää P1 ja P3, pohja rivillä 14.

### Rivi 5 (33-40): koristeet, silta, kyltti, sieni

33. bush: läpinäkyvä, pyöreä P2-pensas, P1-varjo alareunassa, P3-kohokohta, P0-ääriviiva.
34. tree_canopy: läpinäkyvä, pyöreä lehvästö halkaisija noin 14 px, P1 pohja, P2 kohokohta, P0-ääriviiva. Alareuna rivillä 13.
35. tree_trunk: läpinäkyvä, runko sarakkeet 6-9 riveillä 0-15, P4 pohja, P5 kohokohta sarakkeessa 6, P0-ääriviiva.
36. rock_small: läpinäkyvä, P10-pohja, P11-yläosa, P12-kohokohta, P0-ääriviiva, noin 8 x 6 px rivien 9-14 kohdalla.
37. bridge_h: vesi (P8) koko laatassa. Lankkuja P5 rivit 4-11, P4-reunaviivat riveillä 3 ja 12 ovat kaiteita. Vasen ja oikea reuna ovat lankkuja rivillä 4-11.
38. bridge_v: sama pystysuunnassa.
39. sign_post: läpinäkyvä, P4-tolppa sarakkeet 7-8 riveillä 6-15, P5-kyltti rivit 2-6 sarakkeet 3-12, P0-ääriviiva, P6-tekstipisteitä.
40. mushroom_red: läpinäkyvä, hattu P13 rivit 6-9 sarakkeet 5-10, varsi P6 rivit 10-13 sarakkeet 7-8, P12-pilkut hatussa, P0-ääriviiva.

Inference: laatat 01-08, 09-28 ja 37-38 ovat opaque (ei alpha-kanavaa). Laatat 29-36, 39-40 ovat läpinäkyviä.

### Esimerkkiskene (12 x 8 ruudukko)

Luetaan vasemmalta oikealle (x 0-11) ja ylhäältä alas (y 0-7). Numerot ovat laattanumeroita. Esikatselu piirretään 4x: 768 x 512 px.

```
y0: 01 02 03 01 34 34 02 03 01 36 02 01
y1: 02 01 03 02 35 35 01 18 11 11 19 01
y2: 01 03 02 01 01 01 01 10 05 06 12 01
y3: 02 02 01 03 01 01 01 17 09 09 20 01
y4: 30 01 01 22 01 32 01 01 31 01 01 01
y5: 01 01 36 22 01 01 01 33 01 01 01 40
y6: 01 01 01 23 21 21 21 21 21 21 21 01
y7: 28 28 28 01 01 01 01 01 01 01 01 39
```

Huomioita sceneen:
- Lampi on x 7-10, y 1-3. Reunat: y1 on 18, 11, 11, 19. y2 on 10, 05, 06, 12. y3 on 17, 09, 09, 20.
- Polku: y4-y5 pystysuunnassa x3 (22), y6 kulmasta 23 vaakapolulle 21, joka päättyy x10:een. Umpipiha on tarkoituksella (näyte, ei verkkoa).
- Scene ei käytä laattoja 04, 07, 08, 13, 14, 15, 16, 24, 25, 26, 27, 29, 37, 38. Kohdan 9 tarkistuslistassa on kaikki laatat, jotka eivät ole näytteessä.

Inference: scene on näyte, ei valmis kenttä. Sen tarkoitus on näyttää, että reunat täsmäävät.

---

## 4. Paketin tiedostot

- `tileset_sheet.png`: 128 x 80 px, kaikki 40 laattaa järjestyksessä, läpinäkyvä tausta.
- `tiles/tile_NN_nimi.png`: 40 yksittäistä 16 x 16 px PNG-tiedostoa, NN kaksinumeroinen (esim. `tile_01_grass_fill_a.png`, `tile_18_shore_inner_se.png`). Nimet ovat taulukon mukaiset, pienellä kirjoituksella ja alaviivoilla.
- `preview.png`: esimerkkiskene, 768 x 512 px (4x).
- `LICENSE.txt`: lisenssiteksti (kohta 5).
- `README.txt`: käyttöohje ja AI-ilmoitus (kohta 6).

Inference: tiedostojen nimet on valittu niin, että ne toimivat myös Windowsissa ja Linuxissa (ei välilyöntejä, ei ääkkösiä).

---

## 5. LICENSE.txt (englanniksi, luonnos)

Huom: asianajaja ei ole tarkistanut tätä tekstiä. Vain luonnos.

```
PIXEL TILESET LICENSE (draft, not reviewed by a lawyer)

Licensor: [SELLER NAME]

1. What you may do
You may use the assets in this pack in commercial and non-commercial games,
apps, videos and other projects. You may edit, recolour and combine the
assets with other assets, including in games you sell.

2. What you may not do
You may not resell, redistribute, sublicense or publish the assets as such,
or as part of a larger asset pack, template, tool or collection that is sold
or shared on its own. You may not claim the original files as your own work.

3. Attribution
Credit is not required.

4. No warranty
The assets are provided as they are, without warranty of any kind.

5. Termination
If you break these terms, your license ends. You may then not use the assets
until you comply again.
```

Inference: kohdassa 5 on ehto, jota ei ole pakotettu. Asianajajan on tarkistettava se, ennen kuin sitä myydään.

---

## 6. README.txt (englanniksi, luonnos)

```
PIXEL TILESET: MEADOW AND POND (16 x 16, top-down)

CONTENTS
- tileset_sheet.png: all 40 tiles in one sheet, 8 columns x 5 rows, 128 x 80 px
- tiles/: the same 40 tiles as single 16 x 16 px PNG files
- preview.png: a sample scene of 12 x 8 tiles
- LICENSE.txt: the license
- README.txt: this file

TILE SIZE
16 x 16 px. Tile n sits at column (n-1) mod 8 and row (n-1) div 8 in the sheet.

PALETTE
15 colours plus transparency. Hex codes:
#1B1A2E #2E5E3A #4E8F4A #8CC46A #5E3F28 #8F6240 #D9B572 #24507A
#3F86B8 #A6DCEB #565A68 #8A8FA0 #C7CBD6 #D9476B #F2D04B

HOW TO USE
- Import tileset_sheet.png into your engine or map editor as a tileset with
  16 x 16 tiles, 8 columns. Use nearest-neighbour filtering and no mipmaps,
  so the pixels stay sharp.
- Edge and corner tiles 09 to 20 join grass to water. Path tiles 21 to 27
  join to each other. Place a shore tile on the side where the water is.
- Props (30 to 36, 39, 40) have a transparent background. Place them on
  grass tiles.

AI DISCLOSURE
The tile art was generated by Python code (Pillow) that was written with the
help of an AI coding assistant. The code draws every pixel. No image
generation model was used to create the artwork. The tile layout and the
colour palette were chosen by the seller. [CONFIRM BEFORE PUBLISHING]

Seller contact: [SELLER CONTACT, to be added before publishing]
```

Inference: AI-rivi pitää vahvistaa ennen julkaisua, koska "no image generation model" on päätelmä siitä, miten taide tehdään, ja se on tarkistettava. Kaikki muu tiedosto on luettava läpi.

---

## 7. Myymäläsivun luonnos (itch.io, englanniksi)

Kenttä (draft):

- Title: Meadow and Pond Tileset (16x16 Top-Down)
- Tagline: 40 pixel art tiles for grass, water shores, dirt paths and small props in top-down games.
- Price: 10 USD (päätössivulta, paatos-1d.md)
- Classification: Asset pack
- Tags: tileset, pixel-art, top-down, 16x16, rpg, asset-pack, grass, water, path

Description:

```
Meadow and Pond is a 16 x 16 pixel tileset for top-down games.

WHAT IS INSIDE
- 40 tiles in one sheet (128 x 80 px) and as single files
- Grass in 3 variants, dirt, sand, stone and two water tiles
- 12 shore tiles that join grass to water on edges and corners
- 7 path tiles (straight, corners and a cross)
- Cliff face, stone block, flowers, tall grass, bush, tree, small rock,
  bridge (2 directions), sign post and mushroom
- A preview image with a sample scene

PALETTE
15 colours, shown in the README.

LICENSE
You can use the tiles in commercial and non-commercial games. You cannot
resell or redistribute the tiles as such. No credit is required.

AI DISCLOSURE
The tile art was drawn by Python code. The tile list, the colour palette
and the drawing code were written by an AI assistant. No image generation
model was used to create the artwork.
```

Huom: kaikki ominaisuudet ovat päätelmiä laatujen listasta (speksin tiedot), eivät todennettuja myyntiväitteitä. Älä lisää sanoja kuten "best", "professional" tai "seamless" ilman todistetta.

Inference: tagit ovat itch.io:n nykyisiä tageja, koska ne näkyvät hakutulosten URL-osoitteissa (tag-16x16, tag-tileset, tag-top-down, tag-pixel-art, tag-asset-pack, tag-16-bit, hakutulos). Oikeat tagit tarkistetaan julkaisun yhteydessä, koska itch.io:ta ei avattu.

Ei julkaistu. Julkaisu vaatii omistajan kyllä-vastauksen (RULES.md, kohta 1).

---

## 8. itch.io:n säännöt AI-sisällöstä

Kyllä-vastaus: itch.io vaatii generatiivisen tekoälyn ilmoituksen asset-tekijöiltä.

- Ilmoituskenttä: "Generative AI Disclosure" on lisätty sivun muokkausnäkymään, ja foorumivastauksen mukaan se on pakollinen asseteille (ei vahvistettu itch.io:n omasta ohjeesta). Kenttä kysyy, sisältääkö projekti generatiivista tekoälyä. Kohdat ovat grafiikka, ääni, teksti ja koodi. (80.lv, hakutulos: https://80.lv/articles/asset-creators-on-itch-io-now-have-to-disclose-the-use-of-generative-ai ; PC Gamer, hakutulos: https://pcgamer.com/software/platforms/indie-distribution-platform-itch-io-now-requires-asset-creators-to-disclose-the-use-of-generative-ai-in-their-work ) (no Finnish source found)
- Tekoälyä käyttäneet assetit on merkittävä AI Generated -tunnisteella, vaikka tekijä olisi muokannut niitä käsin (Engadget, hakutulos: https://www.engadget.com/ai/itchio-marketplace-now-requires-asset-creators-to-disclose-their-use-of-generative-ai-130031999.html ). (no Finnish source found)
- Merkitsemättömiä sivuja ei indeksoida selailusivuille (Game Developer, hakutulos: https://gamedeveloper.com/production/itch-wants-asset-creators-to-disclose-when-they-ve-used-generative-ai ). (no Finnish source found)
- "No AI" -tunniste ja suodatin: projektit, joissa ei ole tekoälyä, saavat tunnisteen (80.lv, hakutulos). (no Finnish source found)
- Siirtymäaika: itch.io:n foorumin ilmoituksen mukaan tekijät saavat päivittää sivunsa, minkä jälkeen käyttäjien ilmoitukset hoitavat merkitsemättömät sivut (https://itch.io/post/11412333 , hakutulos, ei avattu). (no Finnish source found)
- Käyttäjien foorumiviestien mukaan vielä merkitsemättömiä assetteja oli useita tuhansia (https://itch.io/post/15720644 ja https://itch.io/post/15393753 , hakutulokset, käyttäjien viestejä, ei virallisia). Siirtymäajan nykyinen tila ei selvinnyt. (no Finnish source found)
- Itch.io:n toimenpiteistä AI-sisällön poistamiseksi on uutinen (frvr.com, otsikko "Indie storefront Itch.io deletes 'a couple terabytes of AI slop'", hakutulos, päivämäärä epäselvä, https://frvr.com/blog/news/indie-storefront-itch-io-deletes-a-couple-terabytes-of-ai-slop-as-the-marketplace-is-spammed-with-ai-games-and-assets/ ). (no Finnish source found)

Rajaus: itch.io:n omaa ohjesivua ja virallista ilmoitusta ei avattu. Kaikki yllä olevat ovat hakutulosten tiivistelmiä tai käyttäjäviestejä. Sääntö koskee asseteja. Pelit voivat kuulua samaan sääntöön (80.lv, hakutulos: tunniste näkyy myös pelikirjastossa). (no Finnish source found)

Inference: koska paketti on koodilla tehty ja koodi on kirjoitettu tekoälyavustajalla, paras linja on merkitä "kyllä" ja kertoa tarkasti, mitä tehtiin. Mikään lähde ei kerro, onko koodilla piirretty grafiikka "generatiivista tekoälyä" itch.io:n määritelmän mukaan. Omistajan on päätettävä tämä ennen julkaisua.

---

## 9. Tarkistuslista (checker ajaa tämän)

Tiedostot ja koko:
- [ ] tileset_sheet.png on 128 x 80 px.
- [ ] tiles/ sisältää tasan 40 PNG-tiedostoa, kukin 16 x 16 px.
- [ ] Sheetin laatta n vastaa tiles/-kansion tiedostoa n (pikseli-identtinen).
- [ ] preview.png on 768 x 512 px ja vastaa kohdan 3 skenen numeroita.
- [ ] Tiedostonimet vastaavat taulukkoa (kohta 3), eivät sisällä välilyöntejä tai ääkkösiä.
- [ ] LICENSE.txt ja README.txt ovat olemassa.

Värit ja läpinäkyvyys:
- [ ] Erilaisia (R,G,B)-arvoja alpha 255 -pikseleistä on enintään 15.
- [ ] Jokainen näkyvä väri on kohdan 2 hex-listalla.
- [ ] Alpha-arvo on vain 0 tai 255, ei välillisiä arvoja.
- [ ] Laatat 29-36, 39, 40 ovat läpinäkyviä taustoiltaan. Laatat 01-28, 37, 38 ovat täysin opaque.

Saumat ja reunat:
- [ ] Ruohoalueen hajapisteet (P1, P3) eivät ole laatan reunarenkaalla (rivit 0 ja 15, sarakkeet 0 ja 15).
- [ ] Laatat 09-20: vesi on määritellyllä sivulla ja vaahtoviiva P9 on oikealla puolella.
- [ ] Laatat 21-27: polun reuna täsmää naapurilaatan kanssa (sama pikseliväri reunassa, kun yhteinen reuna on polun kohdalla).
- [ ] Skenessä vierekkäisten laattojen reunat täsmäävät, paitsi kohdat, joissa vesi ja ruoho kohtaavat. Niissä vesi on määritellyllä sivulla.

Lisenssi ja AI:
- [ ] LICENSE.txt sisältää kohdan "What you may do" ja "What you may not do".
- [ ] README.txt sisältää "AI DISCLOSURE" -osion ja sanan "Pillow". Sen jälkeen [CONFIRM BEFORE PUBLISHING] on poistettu, kun omistaja on vahvistanut.
- [ ] Myymäläsivun AI-kohta on mukana (kohta 7).

Sisältö:
- [ ] Laattojen lukumäärä kuvauksessa on sama kuin tiedostoissa (40).
- [ ] Väriluku kuvauksessa on sama kuin tiedostoissa (15).

Laatat, jotka eivät ole skenessä (kohta 3): 04, 07, 08, 13, 14, 15, 16, 24, 25, 26, 27, 29, 37, 38. Niiden tarkistus tehdään erikseen, koska ne eivät näy esikatselussa. Tarkistus: pikselien silmäys ja reunasääntö.

Inference: tarkistuslistan koodivetoiset kohdat (koko, väriluku, alpha, tiedostonimet) voi ajaa Pillow-skriptillä. Saumojen tarkistus on osittain visuaalinen, koska ostajan hyväksyntää ei voi mitata koodilla.

---

## Sources

1. Päätössivu, tuote-5k vaihe 1d, hinta 10 USD ja tarkistukset (paikallinen tiedosto) /home/user/taitomaatti/work/tuote-5k/paatos-1d.md (accessed 2026-12-16)
2. Tuote-5k 1d, käytännöt, itch.io:n ja Gumroadin käytännöt (paikallinen tiedosto) /home/user/taitomaatti/work/tuote-5k/1d-kaytannot.md (accessed 2026-12-16)
3. itch.io top sellers, tag-16x16 ja tag-tileset (hakutulos) https://itch.io/game-assets/top-sellers/store/tag-16x16/tag-tileset?page=3 (accessed 2026-12-16)
4. itch.io top sellers, tag-16x16 ja tag-top-down (hakutulos) https://itch.io/game-assets/top-sellers/store/tag-16x16/tag-top-down (accessed 2026-12-16)
5. itch.io top rated, tag-asset-pack ja tag-top-down (hakutulos, tiivistelmä) https://itch.io/game-assets/top-rated/store/tag-asset-pack/tag-top-down (accessed 2026-12-16)
6. itch.io, Topdown Legends (kokoelma, hakutulos) https://itch.io/s/157667/topdown-legends (accessed 2026-12-16)
7. itch.io, Top down pixel assets bundle (hakutulos) https://itch.io/s/156013/top-down-pixel-assets-bundle (accessed 2026-12-16)
8. PC Gamer, itch.io requires asset creators to disclose generative AI (hakutulos) https://pcgamer.com/software/platforms/indie-distribution-platform-itch-io-now-requires-asset-creators-to-disclose-the-use-of-generative-ai-in-their-work (accessed 2026-12-16)
9. Game Developer, itch wants asset creators to disclose AI (hakutulos) https://gamedeveloper.com/production/itch-wants-asset-creators-to-disclose-when-they-ve-used-generative-ai (accessed 2026-12-16)
10. 80.lv, asset creators on itch.io now have to disclose generative AI (hakutulos) https://80.lv/articles/asset-creators-on-itch-io-now-have-to-disclose-the-use-of-generative-ai (accessed 2026-12-16)
11. Engadget, Itch.io marketplace now requires asset creators to disclose (hakutulos) https://www.engadget.com/ai/itchio-marketplace-now-requires-asset-creators-to-disclose-their-use-of-generative-ai-130031999.html (accessed 2026-12-16)
12. itch.io forum, announcement of Generative AI Disclosure (hakutulos, ei avattu) https://itch.io/post/11412333 (accessed 2026-12-16)
13. itch.io forum, user post on unanswered assets (hakutulos, käyttäjäviesti) https://itch.io/post/15720644 (accessed 2026-12-16)
14. itch.io forum, user post on delisting of non-disclosed assets (hakutulos, käyttäjäviesti) https://itch.io/post/15393753 (accessed 2026-12-16)
15. frvr.com, Indie storefront Itch.io deletes "a couple terabytes of AI slop" (hakutulos, päivämäärä epäselvä) https://frvr.com/blog/news/indie-storefront-itch-io-deletes-a-couple-terabytes-of-ai-slop-as-the-marketplace-is-spammed-with-ai-games-and-assets/ (accessed 2026-12-16)

## Gaps

- itch.io:n sivut eivät avautuneet tästä ympäristöstä (DNS-virhe). Kaikki itch.io-väitteet ovat hakutulosten tiivistelmiä tai foorumiviestejä, eikä virallista ohjesivua ole luettu.
- Ei yhtään myyntilukua tai myynnin järjestystä asset-paketeille. Teeman "suosio" ei ole todennettu.
- Ei suomenkielisiä lähteitä itch.io:lle, tekoälysäännölle, lisensseille tai verotukselle. Kaikki on merkitty "(no Finnish source found)".
- itch.io:n AI-sääntö: nykyinen siirtymäaika ja se, miten koodilla piirretty grafiikka luokitellaan, eivät selvinneet. Omistajan on päätettävä kenttä ja tarkistettava itch.io:n virallinen teksti ennen julkaisua.
- Ei tarkistettu, onko itch.io:n tagit (kohta 7) nykyiset ja hyväksytyt.
- LICENSE.txt ei ole lakimiehen tarkistama.
- Pikselien laatua ja ostajan halua ei voi arvioida koodilla. Ihmisen arviointi puuttuu.
- Myymäläsivun luonti, hinnan asetus ja julkaisu eivät ole tarkistettuja (Gap, ei tehty).
- Paletti on oma, eikä sen ole todettu olevan tarpeeksi kontrastinen pienessä koossa. Tämä näkyy vasta piirretystä esikatselusta.
