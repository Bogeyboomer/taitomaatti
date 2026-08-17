---
name: supabase-edge-functions
description: "Supabase Edge Functions serverless-logiikka — Deno runtime, JWT-suojaus, RLS-integraatio, secrets, lokaali kehitys. Käytä: edge function, serverless, Deno, backend logiikka, webhook, custom email."
---

# Supabase Edge Functions — Serverless Backend 2026

Serverless Deno-funktiot lähellä käyttäjää. Lähes nolla cold start. RLS-politiikat toimivat automaattisesti käyttäjän auth-headerin kautta.

## Milloin käyttää

- Tarvitaan backend-logiikkaa ilman omaa serveriä (maksuprosessointi, webhookit, AI-kutsut)
- Sähköpostit omalla templatella (Resend-integraatio)
- Kolmannen osapuolen API-kutsut joihin tarvitaan salaisia avaimia
- Cron-ajastettu data-prosessointi

## Rakenne

```
supabase/
  functions/
    _shared/           ← jaetut apufunktiot (ei omaa funktiota)
      supabaseClient.ts
    send-email/
      index.ts
    process-payment/
      index.ts
```

## Prosessi

### 1. Luo funktio

```bash
supabase functions new send-email
```

### 2. Kirjoita logiikka (Deno + Web APIs)

```typescript
// supabase/functions/send-email/index.ts
import { createClient } from 'jsr:@supabase/supabase-js@2'

Deno.serve(async (req) => {
  // Käyttäjän auth header välitetään automaattisesti
  const supabase = createClient(
    Deno.env.get('SUPABASE_URL')!,
    Deno.env.get('SUPABASE_ANON_KEY')!,
    { global: { headers: { Authorization: req.headers.get('Authorization')! } } }
  )

  const { data: user } = await supabase.auth.getUser()
  if (!user.user) return new Response('Unauthorized', { status: 401 })

  const { name } = await req.json()
  // ... business logic ...

  return new Response(JSON.stringify({ ok: true }), {
    headers: { 'Content-Type': 'application/json' },
  })
})
```

### 3. JWT-suojaus config.toml:ssa

```toml
# supabase/config.toml
[functions.send-email]
verify_jwt = true      # PAKOLLINEN — ilman tätä kuka tahansa voi kutsua
```

### 4. Secrets (älä kovakoodaa)

```bash
supabase secrets set RESEND_API_KEY=re_xxx
supabase secrets set STRIPE_SECRET_KEY=sk_xxx
```

```typescript
const apiKey = Deno.env.get('RESEND_API_KEY')!
```

### 5. Jaetut apufunktiot (_shared)

```typescript
// supabase/functions/_shared/cors.ts
export const corsHeaders = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
}

// Funktiossa:
import { corsHeaders } from '../_shared/cors.ts'
if (req.method === 'OPTIONS') return new Response('ok', { headers: corsHeaders })
```

### 6. Lokaali kehitys

```bash
supabase start
supabase functions serve send-email --env-file supabase/.env.local
```

### 7. Deploy

```bash
supabase functions deploy send-email
```

### 8. Kutsu frontendistä

```typescript
const { data, error } = await supabase.functions.invoke('send-email', {
  body: { name: 'Jani', eventId: 'abc123' },
})
```

## Riippuvuudet — npm: ja jsr: prefix

```typescript
// OiKEIN — npm: tai jsr: prefix
import Stripe from 'npm:stripe@16'
import { Resend } from 'npm:resend@4'
import { createClient } from 'jsr:@supabase/supabase-js@2'

// VÄÄRIN — bare specifier
import Stripe from 'stripe'
```

## Parhaat käytännöt

- Käytä Web API:ja (`fetch`, `WebSocket`) — ei Axios, ei node-ws
- Älä luo riippuvuuksia funktioiden välille
- `verify_jwt = true` kaikille suojatuille funktioille
- Jaettu logiikka `_shared`-kansioon, ei kopioi
- Lokaali `.env.local` sekretille, ei `config.toml`-tiedostoon

## Yleisimmät käyttötapaukset Pukkarissa

| Funktio | Kuvaus |
|---------|--------|
| `send-event-notification` | Sähköposti-ilmoitus uudesta tapahtumasta |
| `process-rsvp` | RSVP-logiikka + puhetit |
| `generate-stats` | Tilastojen laskenta PostgreSQL-kyselyillä |
| `stripe-webhook` | Maksuprosessointi (jos premium-ominaisuus) |

## Resurssit

- [Supabase Edge Functions Docs](https://supabase.com/docs/guides/functions)
- [Deno runtime guide](https://eastondev.com/blog/en/posts/dev/20260503-supabase-edge-functions/)
- [Complete guide 2026](https://metadesignsolutions.com/blog/supabase-edge-functions-complete-guide-serverless-backend-2026)
