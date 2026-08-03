# supabase-oauth-kirjautuminen

Lisää sosiaalinen OAuth-kirjautuminen (GitHub, Google, Apple) Supabase-sovellukseen — PKCE-virta, callback-käsittely, istunnon pysyvyys React-sovelluksessa.

## Milloin käytät tätä taitoa

- Sovellukseen tarvitaan "Kirjaudu GitHubilla" / "Kirjaudu Googlella" -painike
- Supabase-projekti on jo olemassa (perus email/salasana-auth toimii tai puuttuu)
- React + supabase-js v2 -stack

## Konfigurointi Supabase-dashboardissa

```
Auth > Providers > [Provider] → Enable
```

- **GitHub**: Settings > Developer settings > OAuth Apps — callback URL: `https://<ref>.supabase.co/auth/v1/callback`
- **Google**: Cloud Console > Credentials > OAuth Client ID — lisää callback "Authorized redirect URIs" -listaan
- **Apple**: Vaatii `.p8`-avain + Service ID (ei App Bundle ID) — avain vanhenee 6 kk välein, muista rotaatio tai auth hajoaa äänettömästi

Auth > URL Configuration: lisää sovelluksen redirect-URL:t (esim. `https://yourapp.com/auth/callback`). Preview-deployille wildcard: `https://*.vercel.app/**`

## React-toteutus

```tsx
// Aloita kirjautuminen
const handleLogin = async (provider: 'github' | 'google' | 'apple') => {
  await supabase.auth.signInWithOAuth({
    provider,
    options: { redirectTo: `${window.location.origin}/auth/callback` }
  })
}

// auth/callback-sivu — vaihda code sessioksi
export default function AuthCallback() {
  useEffect(() => {
    const code = new URLSearchParams(window.location.search).get('code')
    if (code) {
      supabase.auth.exchangeCodeForSession(code)
        .then(() => router.replace('/dashboard'))
    }
  }, [])
  return <p>Kirjaudutaan...</p>
}

// Kuuntele istuntomuutoksia (App.tsx tai layout)
useEffect(() => {
  const { data: { subscription } } = supabase.auth.onAuthStateChange(
    (event, session) => { setUser(session?.user ?? null) }
  )
  return () => subscription.unsubscribe()
}, [])
```

## PKCE-virta (oletus v2:ssa)

supabase-js v2 käyttää PKCE-virtaa automaattisesti. Älä käytä implicit flow -tapaa (token URL-hash:ssa = turvallisuusriski). PKCE:ssä:
- Ennen redirect: `code_verifier` tallennetaan localStorageen
- Callback palauttaa `?code=...` query-parametrin
- `exchangeCodeForSession(code)` vaihtaa koodin sessioksi — koodi vanhenee 5 min, kertakäyttöinen

## Yleisimmät ongelmat

| Ongelma | Syy | Korjaus |
|---------|-----|---------|
| `invalid redirect URL` | URL ei täsmää dashboardin listaan | Lisää tarkka URL Auth > URL Config -kohtaan (myös trailing slash!) |
| Sessio katoaa redirectin jälkeen | Callback ei kutsu `exchangeCodeForSession` | Varmista callback-sivu kutsuu sitä ennen redirectiä |
| Apple-auth hajoaa yhtäkkiä | `.p8`-avain vanhentunut | Rotoi avain 6 kk välein, aseta kalenteri-muistutus |
| `router.refresh()` ei päivitä UI:ta | Auth-tila ei propagoidu | Käytä `onAuthStateChange` eikä `getSession()` suoraan |

## Tärkeä: Yksi supabase-asiakas

Luo `createClient()` vain kerran (ei komponenteissa tai hookeissa):

```tsx
// lib/supabase.ts
import { createBrowserClient } from '@supabase/ssr'
export const supabase = createBrowserClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!
)
```

## Linkit

- [Supabase Social Login Docs](https://supabase.com/docs/guides/auth/social-login)
- [PKCE Flow](https://supabase.com/docs/guides/auth/sessions/pkce-flow)
- [Redirect URLs](https://supabase.com/docs/guides/auth/redirect-urls)
