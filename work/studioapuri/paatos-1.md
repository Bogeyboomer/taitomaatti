# Päätössivu: studioapuri

Decision: Rakennetaanko ihmisen näköinen apuri, joka näkyy striimissä "toisena kamerana" samassa studiossa?

Recommendation: Ei nyt. Halvinkin laillinen tapa maksaa meille noin 60 - 138 $ kuukaudessa yhtä aktiivista striimaajaa kohden, kun kilpailijat pyytävät 5 - 27 $/kk, eikä kenenkään maksuhalusta kalliimpaan ole näyttöä. Lisäksi reaaliaikaisuus vuokratulla näytönohjaimella ja suomen huulten liike ovat todistamatta, eikä hahmo pyöri RTX 2070 Superilla pelin rinnalla. Jos apuri-ideaa jatketaan, jatketaan ilman videohahmoa: ihmismäinen ääni ja käytös suomeksi ja englanniksi, kulu noin 2 - 4 $ per 3 tunnin striimi, ja ensin testi omalla striimilläsi.

Evidence:
- Koko ketju (näytönohjain, puheentunnistus, ääni, kielimalli) avoimella mallilla LiveTalking + MuseTalk: 3,01 - 6,91 $ per 3 h striimi, 60,20 - 138,20 $ per 20 striimiä. Laskut tarkistettu, syöttöhinnat hakutuloksia. https://github.com/lipku/LiveTalking
- Valmiit palvelut pelkälle hahmolle: HeyGen 0,05 $/s eli 540 $ per 3 h striimi, Tavus ja D-ID noin 47 - 81 $. https://developers.heygen.com/docs/pricing.md
- MuseTalk sallii kaupallisen käytön (MIT), Wav2Lip ei. Kaupallisuudesta pitää vielä sopia HDTF-aineiston omistajan kanssa. https://github.com/TMElyralab/MuseTalk
- Hahmo-ohjelma tekee yksinään 42 kuvaa sekunnissa RTX 3080 Ti:llä (raja 25); 2070 Super on heikompi ja sen 8 GB muisti menee pelille ja puheentunnistukselle. https://github.com/lipku/LiveTalking
- Kielimalli maksaa vain noin 0,02 - 0,07 $ per striimi (Claude Haiku 5.5, 0,10 / 0,50 $ per miljoona tokenia, sivu avattu). https://platform.claude.com
- Kilpailijaa, joka näyttäisi apurin ihmisen näköisenä vieraana toisessa kamerakuvassa, ei löytynyt (haku, ei todiste puuttumisesta).

Cost: Päätös ei maksa mitään. Äänipohjaisen apurin testi omalla striimillä maksaisi rajapintamaksuina noin 2 - 4 $ per 3 h ja vaatisi rajapinta-avaimen; se tulee erikseen hyväksyttäväksi uudella kortilla.

Reversible: kyllä. Mitään ei ole rakennettu, ja selvitys säilyy, jos hinnat laskevat.

Confidence: 0.75 sille, ettei videohahmo kannata nyt (kulut ja oma kone selviä, mutta syöttöhinnat ovat hakutuloksia). 0.5 sille, että äänipohjainen apuri kannattaa; maksuhalukkuudesta ei ole näyttöä.

Open questions:
- Puheentunnistuksen, äänen ja näytönohjaimen hinnat ovat kolmansien osapuolten lukuja; Deepgramin kaksi lukua ovat ristiriidassa.
- EU:n tekoälysäädöksen artikla 50 ja voimaantulopäivä 2.8.2026 ovat varmistamatta (EUR-Lex ja Traficom eivät auenneet).
- Liidi korjasi tarkistajan kaksi viimeistä sanamuotovirhettä itse; niitä ei tarkistettu uudelleen.
- Streamlabsin 0 €:n testi (ymmärtääkö se suomen ja englannin sekakieltä) on yhä tekemättä ja olisi halvin tapa selvittää äänipohjaisen apurin aukko.
