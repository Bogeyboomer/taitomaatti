# Päätössivu: tuote-peli, pelaaja-assistentti

Decision: Rakennetaanko omistajan ehdottama pelaaja-assistentti (tekoälyhahmo webkamerakuvan vieressä, joka juttelee striimaajan kanssa ja voi valmentaa)?

Recommendation: Ei rakenneta vielä myytävää tuotetta. Ensin 0 €:n kokeilu: testaat valmista kilpailijaa (Streamlabsin agentin ilmainen 100 vuorovaikutusta tai ai_licia) yhdellä tai kahdella omalla striimilläsi. Kokeilu vastaa ainoaan kysymykseen, jota haku ei voi ratkaista: parantaako puhuva apuri striimiä ja mihin nykyiset tuotteet kompastuvat. Jos kompastus löytyy (esimerkiksi suomen ja englannin sekakieli, viive tai hahmon tyhmyys), se on KYROBOTin aukko, ja sen jälkeen agentit rakentavat prototyypin.

Mikä tuote on: striimaaja lisää lähetykseensä hahmon (mies tai nainen), joka kuulee striimaajan puheen ja vastaa äänellä. Tilat voivat olla jutustelu, valmentaja tai tsemppari. Katsoja näkee hahmon kameran vieressä ja kuulee keskustelun. Myynti kuukausimaksulla.

Evidence (pääosin hakutuloksia; ei suomalaista lähdettä):
- Streamlabs (Logitech) julkaisi saman idean, Intelligent Streaming Agentin, syyskuussa 2025. Se sisältyy Ultra-tilaukseen 27 $/kk (1 000 vuorovaikutusta kuussa); ilmaiseksi 100 vuorovaikutusta kertaalleen. https://streamlabs.com/intelligent-streaming-agent , https://streamlabs.com/ultra
- ai_licia myy beta-tasoja 4,99 £/kk ja 9,99 £/kk. Nexin hinnat ovat ristiriitaisia (noin 15 - 42 $/kk, tai ilmainen omilla rajapinta-avaimilla). https://www.producthunt.com/posts/ai_licia-1 , https://www.theresanaiforthat.com/ai/nexi-ai-streamer
- Ilmainen avoin Open-LLM-VTuber (MIT, 15,3k tähteä, sivu avattu) tekee puhuvan hahmon, mutta asennus vaatii teknistä osaamista eikä OBS-tukea mainita. https://github.com/Open-LLM-VTuber/Open-LLM-VTuber
- Käyttökulu pilvessä: puheentunnistus ja puhesynteesi noin 0,70 - 1,27 $/h ennen kielimallia; puheesta puheeseen -mallilla noin 2,5 $/h, todennäköisesti enemmän. Aktiivinen striimaaja (60 h/kk) maksaisi meille noin 42 - 152 $/kk, kun kilpailijat pyytävät 5 - 27 $/kk.
- Yhdenkään palvelun käyttäjä- tai myyntimääriä ei löytynyt. Kumpikaan ehto (maksunäyttö, ilmaisen vaihtoehdon puute) ei täyty.

Cost: Kokeilu 0 €, vie sinulta yhden tilin luomisen (oma valintasi, mikä palvelu) ja 1 - 2 striimiä. Minulta yksi työkutsu kokemusten kirjaamiseen ja vertailuun. Oma prototyyppi myöhemmin maksaisi rajapintamaksuja noin 2 - 8 $ per 3 tunnin testistriimi ja vaatii rajapinta-avaimen, joten se tulee erikseen hyväksyttäväksi.

Reversible: kyllä. Kokeilutilin voi poistaa, eikä mitään ole rakennettu.

Confidence: 0.8 sille, ettei nyt kannata rakentaa myytävää tuotetta (tarkistaja vahvisti molempien ehtojen kaatumisen). 0.6 sille, että kokeilu kannattaa: idea on lähimpänä KYROBOTin ydintä, joten opittu hyödyttää KYROBOTin päätuotetta vaikka tästä ei tulisi omaa tuotetta.

Open questions:
- Tarkistajan virheet 1, 2, 4, 5, 6 ja 9 on korjattu tälle sivulle, mutta selvitystiedostoon jäivät korjaamatta (tarkistusbudjetti käytetty).
- Tukeeko yksikään kilpailija suomea tai suomen ja englannin sekakieltä: ei selvitetty. Tämä on mahdollinen aukko, mutta arvaus.
- Onko Streamlabsin agentti käytettävissä vain Streamlabs Desktopissa vai myös OBS:ssä: ei varmistettu.
- Kielimallin hinta ja vastausviive: ei mitattu.
- Valmentajatila vaatii pelidataa; Riot estää muistin lukemisen 6.10.2026 alkaen, joten vain viralliset rajapinnat käyvät.
