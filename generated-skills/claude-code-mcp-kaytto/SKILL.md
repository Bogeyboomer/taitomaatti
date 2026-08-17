---
name: claude-code-mcp-kaytto
description: "Claude Code MCP-palvelinten käyttö projekteissa — asennus, konfiguraatio, parhaat palvelimet 2026. Käytä: MCP, MCP-palvelin, lisää MCP, Gmail MCP, GitHub MCP, connect tool, MCP-työkalu, mcp server."
---

# Claude Code MCP-palvelinten käyttö 2026

MCP (Model Context Protocol) laajentaa Claude Coden kykyjä ulkoisiin järjestelmiin: sähköpostiin, GitHubiin, tietokantoihin ja selaimeen. Kolmesta kuuteen palvelinta on optimaalinen määrä.

## Milloin käyttää

- Haluat Clauden lähettävän/lukevan sähköposteja (Gmail MCP)
- Haluat Clauden tekevän GitHub-toimintoja suoraan (PR:t, issuet)
- Tarvitaan Supabase/PostgreSQL-kyselyt Claude Code -sessiossa
- Automaattinen raportointi (Routines + MCP)

## Parhaat MCP-palvelimet 2026

| Palvelin | Käyttö |
|----------|--------|
| **GitHub** | PR:t, issuet, koodiselaus |
| **Gmail** | Sähköposti-draft/lähetys |
| **Supabase / Postgres** | Tietokantakyselyt |
| **Playwright** | Selaintestaus ja -automaatio |
| **Context7** | Kirjastodokumentaatio reaaliajassa |
| **Sentry** | Virheseuranta ja logit |

## Asennus

### 1. Projektikohtainen MCP (.claude/settings.json tai CLAUDE.md)

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"
      }
    },
    "supabase": {
      "command": "npx",
      "args": ["-y", "@supabase/mcp-server-supabase@latest"],
      "env": {
        "SUPABASE_ACCESS_TOKEN": "${SUPABASE_ACCESS_TOKEN}"
      }
    }
  }
}
```

### 2. Globaali asennus (~/.claude/settings.json)

```bash
claude mcp add github --scope user
```

### 3. Salaisuudet env-blokkiin (ei suoraan configiin)

```bash
# .envrc tai shell profile
export GITHUB_TOKEN=ghp_xxx
export SUPABASE_ACCESS_TOKEN=sbp_xxx
export GMAIL_CREDENTIALS_PATH=~/.config/gmail-creds.json
```

```json
{
  "mcpServers": {
    "github": {
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"   // ← viittaus, ei kovakoodattu
      }
    }
  }
}
```

## Claude Code + MCP arkkitehtuuri

Claude Code käyttää **Tool Search** -järjestelmää: se hakee MCP-skeeman vain tarvittaessa. Tämä vähentää kontekstikäyttöä ~95% verrattuna kaikkien toolien etukäteislataukseen.

```
Claude Code -sessio
  ├── CLAUDE.md  (ohjeet mitä MCP:tä milloinkin käyttää)
  ├── GitHub MCP  (PR/issue-operaatiot)
  ├── Gmail MCP   (raporttien lähetys)
  └── Supabase MCP (tuotantodatan kyselyt read-only)
```

## Turvallisuuskäytännöt

- **Lue lähdekoodi** ennen asennusta — erityisesti community-forkit
- **Käytä virallisia** vendor-julkaisuja (Supabase, Anthropic, GitHub)
- **PostgreSQL read-only** tuotantokannalle — estää vahingolliset mutaatiot
- **Maksimi 3–6 palvelinta** — enemmän hidastaa ja kasvattaa hyökkäyspintaa
- Älä käytä samaa credentials-tiedostoa dev ja prod -ympäristöissä

## Routines + MCP — automaattinen raportointi

Tyypillinen Taitomaatti-pattern:

```
1. Routine käynnistyy (cron-aikataulu)
2. Claude lukee sessioanalyysi.json / taitorekisteri.json
3. WebSearch-MCP → haetaan uudet parhaat käytännöt
4. Päivitetään taidot, commit + push (GitHub-toiminnot)
5. Gmail MCP create_draft → raportti omistajalle
6. Sessio päättyy
```

```json
// .claude/settings.json — Routine-sessiolle
{
  "mcpServers": {
    "gmail": { ... },
    "github": { ... }
  }
}
```

## CLAUDE.md-ohjeet MCP-käytölle

```markdown
## MCP-työkalut
- GitHub MCP: käytä PRien ja issueiden luontiin/lukemiseen
- Gmail MCP: käytä VAIN create_draft tai send_message — älä lue muiden viestejä
- Supabase MCP: read-only kyselyt OK, älä muuta tuotantodataa ilman vahvistusta
```

## Yleisimmät virheet

| Virhe | Ratkaisu |
|-------|----------|
| MCP ei löydy | Tarkista `claude mcp list` — onko asennettu oikeaan scopeen |
| Auth epäonnistuu | Env-muuttujat puuttuvat tai vanhentunut token |
| Liian hidas | Vähennä palvelinten määrä alle 6:een |
| Tool ei toimi Routinessa | Tarkista että MCP on määritelty projektin settings.json:ssa |

## Resurssit

- [Claude Code MCP Docs](https://code.claude.com/docs/en/mcp)
- [Best MCP servers 2026](https://evomap.ai/blog/best-mcp-servers-for-claude-code-2026)
- [MCP security guide](https://codersera.com/blog/best-mcp-servers-claude-code-cursor-2026/)
