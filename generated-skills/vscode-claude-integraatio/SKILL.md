# Claude Code VS Code -integraatio

Claude Code VS Code -laajennus (anthropic.claude-code) on suositeltu päivittäinen työtapa — lisää VS Code -natiiveja ominaisuuksia CLI:n lisäksi.

## Asennus

```bash
code --install-extension anthropic.claude-code
# Tai: Extensions-paneeli → hae "Claude Code"
```

Vaatii: VS Code 1.94.0+, Claude-tilaus (Pro/Max/Team/Enterprise). Ei API-avainta.

## Kolme toimintatilaa

| Tila | Toiminta | Käyttötilanne |
|------|---------|--------------|
| Manual | Vahvistus jokaiselle muutokselle | Kriittiset tiedostot |
| Plan | Suunnitelma → odottaa hyväksyntää | Monimutkaiset tehtävät |
| Edit Automatically | Tekee muutokset suoraan | Rutiinitehtävät |

**Plan-tila on VS Code-eksklusiivia:** suunnitelma avautuu Markdown-dokumenttina, jota voi annotata ennen toteutusta.

## Tärkeimmät näppäinoikotiet

| Näppäin | Toiminto |
|---------|---------|
| `Option+K` / `Alt+K` | @-maininta valitusta koodista |
| Checkpoint-UI | Palaa aiempaan tiedostotilaan (graafinen) |
| `/usage` | Sessiokohtainen token-käyttötilasto |

## @-maininnat tehokkaasti

```
@src/components/EventForm.tsx:45-89   # Tarkat rivit
@supabase/migrations/                  # Kansio
@package.json                         # Yksittäinen tiedosto
```

Käytä riviviittauksia koodin liittämisen sijaan — säästää kontekstiä.

## @browser-integraatio (2026)

Chrome-laajennuksen kanssa Claude voi ohjata selainta VS Code -sessiosta:

```
@browser "Testaa kirjautuminen, katso Network-välilehden virheet"
```

## Session history & pilvijatkuvuus

- Sessiohistoria hakutoiminnolla vasemmassa paneelissa
- Web-sessiot claude.ai:sta voi jatkaa VS Codessa (Web-välilehti)
- Remote Control yhdistää automaattisesti: `"remoteControlAtStartup": true`

## Turvallisuusasetus: estä arkaluontoiset tiedostot

```json
// .claude/settings.json
{
  "permissions": {
    "deny": ["Read(.env*)", "Read(*secret*)", "Read(*key*)"]
  }
}
```

## VS Code vs. Desktop-sovellus

| Ominaisuus | VS Code | Desktop |
|-----------|---------|---------|
| Plan-tila Markdown-dokumenttina | ✓ | — |
| Accept/Reject diff-katselu | ✓ | — |
| Checkpoint-graafi | ✓ | — |
| @browser-integraatio | ✓ | — |
| CLI bash-oikotie (!) | — | ✓ |
| Tab-täydennys | — | ✓ |

## Parhaat käytännöt 2026

1. **Plan-tila ennen isoja muutoksia** — annotoi suunnitelma ennen toteutusta
2. **Lean CLAUDE.md** — pidä projektiohje tiiviinä, Claude lukee sen joka sessio
3. **Git-worktrees rinnakkaisille tehtäville** — `claude --worktree branch-name`
4. **`/usage`-komento** — tarkista välimuistin osumisprosentti ja agenttikulutus
5. **Deny-säännöt .env-tiedostoille** — estä arkaluontoisten tietojen vuotaminen

## TRIGGER

Käytä kun: "vs code", "vscode", "IDE-laajennus", "claude code extension", "Plan mode VS Code", "@browser", "editor-integraatio", "laajennus VS Codeen", "claude VS Codessa"
