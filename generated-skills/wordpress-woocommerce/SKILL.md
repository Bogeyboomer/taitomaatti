# wordpress-woocommerce

WordPress ja WooCommerce kehitys 2026 — lohkoteemat, FSE, theme.json, WooCommerce 10.9 MCP-tuki, PHP 8.4, headless Next.js + WPGraphQL.

## Milloin käytät tätä taitoa

- Rakennat WordPress-sivuston tai WooCommerce-verkkokaupan
- Luot custom-teeman tai lohkoja (Gutenberg blocks)
- Tarvitset headless WordPress -arkkitehtuurin (React/Next.js frontend)
- Päivität vanhaa classic-teemaa block-teemaksi
- Rakennat WooCommerce-tuotekatalogin tai checkoutin

## Block-teemat + FSE (Full Site Editing) ovat standardi 2026

Classic-teemat ovat legacy. Block-teemat ovat oletusvalinta uudelle projektille:

- `theme.json` on design-tokenien auktoritatiivinen lähde (värit, typografia, välit)
- Gutenberg generoi CSS-muuttujat automaattisesti theme.json-pohjalta
- Site Editor hallitsee headerin, footerin, archiivin ja WooCommerce-tuotteisivut visuaalisesti
- Block-teemat lataavat tyylit vain renderoiduille lohkoille → 20-40% pienempi sivupaino

```json
// theme.json — design token esimerkki
{
  "settings": {
    "color": {
      "palette": [
        { "slug": "primary", "color": "#1a1a2e", "name": "Primary" }
      ]
    },
    "typography": {
      "fontSizes": [
        { "slug": "large", "size": "1.5rem", "name": "Large" }
      ]
    }
  }
}
```

## WooCommerce 10.9 — kehittäjälle tärkeät muutokset

- Luonnostilaiset tilaukset luodaan vasta kun asiakas on lähellä ostoa (ei checkout-sivun latauksessa) → vähemmän tietokantakirjoituksia
- Transaktiosähköpostien loki core-toimintona: WooCommerce → Status → Logs
- **Native MCP-tuki**: WooCommerce 10.9 sisältää AI-agenttikyvykkyyksiä (`products-query`, `product-create`, `order-update-status` jne. `woocommerce/`-nimiavaruudessa)

## PHP-versio: tavoittele PHP 8.4

- PHP 8.3: turvallisuuspäivitykset, vakaa, yhteensopiva WP 6.8 kanssa
- PHP 8.4: suositeltu uusille projekteille 2026 — aktiivisesti ylläpidetty, parempi suorituskyky
- Testaa pluginien ja vendor-kirjastojen yhteensopivuus tiukalla `error_reporting`-tasolla ennen deployta

## Starter-teeman valinta

| Teema | Hinta | Paras käyttökohde |
|-------|-------|-------------------|
| **Blocksy** | 69€/v, 1 sivusto | WooCommerce-kauppa — syvin natiiviintegraatio, 31 starter-sivustoa |
| **GeneratePress** | 59€/v, 500 sivustoa | Sisältösivustot, agency multi-site — puhtain koodi, paras suorituskyky |
| **Kadence** | 99€/v, rajaton | Suuri template-kirjasto (90+), Blocks Pro + Shop Kit + AI-työkalut |

## Headless WordPress: Next.js 15/16 + WPGraphQL 2.x

```
WordPress (sisällönhallinta) → WPGraphQL 2.x → Next.js 15 (RSC) → Edge CDN
```

- WPGraphQL on nyt virallisesti suositeltu plugin (ei enää kolmannen osapuolen)
- Next.js React Server Components: staattinen sisältö renderöityy ilman client-puolen JS:ää
- Persistent queries + edge rendering → mediaanikuorma-aika alle 100ms globaalisti
- Lisää **Draft Mode** (Next.js) heti päivä 1 jotta sisällöntuottajat voivat esikatsella luonnoksia

Käytä REST API:a yksinkertaiselle, tasaiselle sisällölle; siirry WPGraphQL:ään vain syvällisesti relaatiopohjaisille tietomalleille.

## Custom-lohkojen kehitys

Webpack/Babel-konfiguraatio on vanhentunut. Käytä:

```bash
npx @wordpress/create-block my-block
```

- Scaffoldaa tuotantovalmiin lohkon kaikilla työkaluilla automaattisesti
- Käytä core-lohkoja ~80% UI-tarpeista; rakenna custom React-lohkot vain erityiselle interaktiivisuudelle
- Build-pipeline: `@wordpress/scripts`

## WordPress 6.8 / 7.0 — rakenna nyt vastaan

- **WP 6.8** (huhtikuu 2026): Pattern Overrides (synkronoidut patternit per-instanssimuokkauksilla), Connectors API alpha
- **WP 7.0** (tulossa): PHP 8.4 hard-minimum, WPGraphQL ja Interactivity API core-ominaisuuksina — rakenna näitä vastaan nyt

## Lähteet

- https://developer.woocommerce.com/2026/06/23/woocommerce-10-9/
- https://neuronthemes.com/wordpress-block-themes-full-site-editing-guide
- https://wppoland.com/en/building-scalable-design-systems-wordpress-gutenberg-2026-guide/
- https://awplife.com/headless-wordpress-next-js-wpgraphql-setup/
- https://make.wordpress.org/core/handbook/references/php-compatibility-and-wordpress-versions/
