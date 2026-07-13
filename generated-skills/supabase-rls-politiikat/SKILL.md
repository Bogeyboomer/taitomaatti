# supabase-rls-politiikat

Supabase Row Level Security -tuotantokäytännöt — monivuokralainen tiimisovellus, auth.uid()-optimointi, SECURITY DEFINER -apufunktiot, Custom Access Token Hooks.

## Milloin käytät tätä taitoa

- Pukkari tai muu Supabase-backend menee tuotantoon ja tarvitset aukkotonta tietoturva
- Rakentamasi sovelluksessa on tiimejä tai organisaatioita (multi-tenant)
- RLS-kyselyt ovat hitaita suurilla tauluilla
- Haluat roolipohjaisen pääsynhallinnan (admin, member, viewer)
- Tarvitset JWT-custom claims -pohjaista pääsynhallintaa

## Kriittinen suorituskykyoptimointi

**auth.uid() kerran, ei per rivi:**

```sql
-- HIDAS: evaluoitu per rivi (100 000 kutsua 100k rivin taulussa)
USING (user_id = auth.uid())

-- NOPEA: evaluoitu kerran per kysely (Postgres initPlan)
USING (user_id = (SELECT auth.uid()))
```

Sama pätee `auth.jwt()`:lle. Indeksoi aina policy-kolumni:

```sql
CREATE INDEX ON documents USING btree (user_id);
CREATE INDEX ON documents USING btree (org_id);  -- multi-tenant
```

## Multi-tenant malli (org_id + Auth Hooks)

85% Supabase SaaS-projekteista käyttää shared-schema-mallia. Turvallisin toteutus:

1. Lisää `org_id` jokaiseen tenant-tauluun
2. Injektoi `org_id` JWT:hen kirjautumisessa **Custom Access Token Auth Hook** -toiminnolla (ei client-puolella)
3. Kirjoita politiikat JWT-vaateiden perusteella:

```sql
CREATE POLICY "tenant isolation"
ON documents FOR ALL
USING (org_id = (SELECT (auth.jwt() ->> 'org_id')::uuid));
```

## Tiimipohjainen pääsy: SECURITY DEFINER -apufunktio

Korreloitu alikysely per rivi on hidas. Käytä sen sijaan SECURITY DEFINER -funktiota:

```sql
CREATE FUNCTION is_team_member(p_team_id uuid)
RETURNS boolean LANGUAGE sql SECURITY DEFINER AS $$
  SELECT EXISTS (
    SELECT 1 FROM team_members
    WHERE team_id = p_team_id
      AND user_id = auth.uid()
  );
$$;

-- Politiikka: yksi nopea kutsu
CREATE POLICY "team access"
ON documents FOR SELECT
USING ((SELECT is_team_member(team_id)));
```

Pidä SECURITY DEFINER -funktiot ei-julkisessa skeemassa (esim. `private`).

## Roolit: app_metadata, EI raw_user_meta_data

`raw_user_meta_data` on muokattavissa client-puolelta — älä käytä pääsynhallintaan. Käytä `app_metadata`:a:

```sql
(auth.jwt() -> 'app_metadata' ->> 'role') = 'admin'
```

## USING + WITH CHECK aina yhdessä

UPDATE-politiikka ilman WITH CHECK antaa käyttäjän muuttaa rivin arvoja joihin ei pitäisi olla oikeuksia:

```sql
CREATE POLICY "own rows"
ON posts FOR ALL
USING (user_id = (SELECT auth.uid()))
WITH CHECK (user_id = (SELECT auth.uid()));
```

## Tarkistuslista tuotantoon

1. Ota RLS käyttöön JOKAISELLA public-skeeman taululla
2. Aja Security Advisor: Dashboard → Database → Linter
3. Indeksoi kaikki policy-kolumnit (user_id, org_id, team_id)
4. Käytä `(SELECT auth.uid())` -muotoa, ei `auth.uid()`
5. SECURITY DEFINER -funktiot `private`-skeemaan
6. Vältä `raw_user_meta_data` pääsynhallinnassa

## Supabase 2026 uutuudet

- **Custom Access Token Hooks** on nyt standardi org_id/role JWT-injektointiin
- **supabase_rbac** Postgres-laajennus (preview) roolihierarkioille ilman custom policy-koodia
- Dashboard-toggle API-pääsyn hallintaan per taulu ilman Postgres grant -komentoja
- Security Advisor löytää puuttuvat WITH CHECK -lausekkeet ja RLS-aukot automaattisesti

## Lähteet

- https://supabase.com/docs/guides/database/postgres/row-level-security
- https://supabase.com/docs/guides/troubleshooting/rls-performance-and-best-practices-Z5Jjwv
- https://supabase.com/docs/guides/auth/auth-hooks/custom-access-token-hook
- https://makerkit.dev/blog/tutorials/supabase-rls-best-practices
