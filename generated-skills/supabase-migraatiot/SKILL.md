# Supabase-migraatiot

Hallitse Supabase-tietokannan skeemamuutoksia turvallisesti CLI-migraatiotyökalulla — deklaratiiviset skeematiedostot, lokaali kehitys, tuotantoon vienti.

## Peruskomennot

```bash
supabase migration new lisaa_tapahtumat    # Luo timestampattu SQL-tiedosto
supabase db diff -f muutos_nimi            # Kaappaa skeemamuutos tiedostoksi
supabase migration up                      # Sovella lokaali
supabase db push                          # Vie tuotantoon (linked remote)
supabase db pull                          # Tuo remote-skeema lokaaliin
supabase db reset                         # Nollaa ja aja kaikki migraatiot alusta
```

## Lokaali kehitysympäristö

```bash
supabase start          # Käynnistä lokaali Postgres + Studio
# Studio: http://localhost:54323
supabase stop
supabase db reset       # Testaa migraatioketju alusta asti
```

## Deklaratiivinen skeema (suositeltu 2026)

Kirjoita haluttu lopputila `.sql`-tiedostoihin, `db diff` generoi migraation automaattisesti.

```
supabase/
  schemas/
    tables.sql          ← Haluttu lopputila (muokkaa tätä)
    rls_policies.sql
    functions.sql
  migrations/
    20250418_xxx.sql    ← Auto-generoitu delta (älä muokkaa käsin)
```

```bash
# Workflow:
# 1. Muokkaa supabase/schemas/*.sql
supabase db diff -f uusi_sarake_nimi
# 2. Tarkasta generoitu SQL
# 3. Testaa
supabase db reset
# 4. Committaa ja vie tuotantoon
supabase db push
```

## Tuotantoturvallisuus

```sql
-- KIELLETTY: älä muuta skeemaa suoraan Table Editorissa tai SQL Editorissa
-- → Rikkoo migraatiohistorian, aiheuttaa sync-virheitä

-- Turvallinen sarakkeen lisäys:
ALTER TABLE events ADD COLUMN location TEXT;

-- Turvallinen nimeäminen (ei DROP+ADD):
ALTER TABLE events RENAME COLUMN old_name TO new_name;
```

## Multi-ympäristö-malli

```bash
# Kehitys
supabase link --project-ref DEV_PROJECT_REF

# Tuotanto (erillinen projekti)
supabase link --project-ref PROD_PROJECT_REF
supabase db push   # Aina CI/CD:stä, ei lokaaliympäristöstä
```

## GitHub Actions CI/CD

```yaml
- name: Push DB migrations
  run: supabase db push --linked
  env:
    SUPABASE_ACCESS_TOKEN: ${{ secrets.SUPABASE_ACCESS_TOKEN }}
    SUPABASE_DB_PASSWORD: ${{ secrets.SUPABASE_DB_PASSWORD }}
```

## Pukkari-projektimalli

```
supabase/
  schemas/
    events.sql           # Tapahtumarakenne
    teams.sql            # Joukkueet ja jäsenet
    rls.sql              # Turvasäännöt
  migrations/
    20250418_initial.sql
    20250421_add_events.sql
    20250428_add_rls.sql
```

## Yleisimmät ongelmat

| Ongelma | Ratkaisu |
|---------|---------|
| `db push` epäonnistuu | Tarkista `supabase migration list` — onko ristiriitoja |
| Lokaali eroaa remotesta | `supabase db pull` → tarkasta diff |
| Migraatio epäonnistuu resetissä | SQL-syntaksivirhe tai viiteavainrikko |

## TRIGGER

Käytä kun: "supabase migraatio", "db push", "supabase migration", "lisää sarake tietokantaan", "skeemamuutos", "supabase CLI workflow", "supabase db diff", "tietokantarakenne Supabase", "deklaratiivinen skeema"
