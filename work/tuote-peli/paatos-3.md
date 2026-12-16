# Päätössivu: tuote-peli, pelaaja-assistentin erottuminen

Decision: Onko meidän pelaaja-assistentillamme riittävä ero kilpailijoihin, jotta sitä kannattaa alkaa rakentaa?

Recommendation: Ei vielä varmaa eroa. Kaksi neljästä erosta on kutistunut: Streamlabs mainostaa puhuvansa "kun striimi on hiljainen", ja ai_licia mainostaa pitkäaikaista katsojamuistia. Jäljelle jää kaksi varmistamatonta eroa: suomen ja englannin sekakieli, ja äänellä puhuva apuri, joka palvelee Twitchin, YouTuben ja Kickin chatteja yhtä aikaa toimien OBS:ssä eikä vain Streamlabsin ohjelmassa. Suosittelen yhden illan 0 €:n testiä: kokeilet Streamlabsin apuria (ilmaiset 100 vuorovaikutusta) omassa striimissäsi suomeksi ja englanniksi. Jos se ei ymmärrä sekakieltä tai sen hiljaisuuspuhe on kömpelöä, meillä on todistettu aukko ja teen kortin prototyypistä. Jos se toimii hyvin, idea jätetään.

Evidence (pääosin hakutuloksia; ei suomalaista lähdettä):
- Streamlabsin co-host "help get the conversation going when the stream is a little quiet by commenting on in-game events and chat activity"; toimii Streamlabs Desktopissa. https://streamlabs.com/content-hub/post/introducing-streamlabs-new-intelligent-streaming-assistant-in-collaboration-with-nvidia-and-inworld-ai
- ai_licialla mainitaan alustojen yli toimiva ja pitkäaikainen katsojamuisti (arvostelusivu, toissijainen). https://contentcreators.com/tools/ailicia-review
- Suomen kieltä ei mainita yhdenkään kilpailijan tiedoissa; kielilistoja ei löytynyt, joten tämä on "ei tietoa", ei "puuttuu".
- Chatin yhdistäminen usealta alustalta on olemassa ilman tekoälyääntä (Restream, Streamlabs Multichat), mutta tekoälyääntä yhdistetyn chatin päällä ei löytynyt. https://support.restream.io/en/articles/2379624-what-is-restream-chat
- Virallinen chatin luku: Twitch ja YouTube kyllä (YouTube 10 000 kiintiöyksikköä päivässä, yksi luku 5), Kick todennäköisesti webhookilla, Instagram vain omalla tilillä lähetyksen aikana, TikTok ei virallista tapaa. https://developers.google.com/youtube/v3/determine_quota_cost

Cost: Testi 0 €, yksi ilta ja Streamlabs-tili (Streamlabs Desktop pitää asentaa, jos käytät nyt OBS:ää). Prototyyppi myöhemmin: uusi kortti, rajapintamaksut noin 2 - 8 $ per 3 tunnin testistriimi, erillinen hyväksyntä.

Reversible: kyllä. Tilin voi poistaa, mitään ei ole rakennettu.

Confidence: 0.7 sille, että nykyinen ero on liian ohut rakentamisen perusteeksi ilman testiä. 0.5 sille, että suomen sekakieli on todellinen aukko; sitä ei pysty selvittämään haulla.

Open questions:
- Tarkoittaako Streamlabsin "kun striimi on hiljainen" striimaajan ääntä vai hiljaista chattia: selviää vain testissä.
- Tarkistajan virheet 1 - 5 on korjattu tälle sivulle, mutta vertailutiedostoon jäivät korjaamatta (budjetti käytetty).
- Kortin budjetti (3 työkutsua, 3 tarkistusta, 0 €) on käytetty. Seuraava vaihe tarvitsee uuden kortin.
- Katsojamuisti on henkilötietoa: tietosuojaseloste ja poisto-oikeus tarvitaan ennen julkaisua.
