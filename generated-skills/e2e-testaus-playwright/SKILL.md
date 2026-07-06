# E2E-testaus Playwrightilla

Lisää end-to-end-testit React+Vite+Supabase-projektiin Playwrightilla — kirjautuminen, sivuvirtaukset, CI-integraatio.

## Milloin käytä

Kun yksikkötestit (Vitest) ja API-testit (pytest) eivät riitä — tarvitaan koko käyttövirran testaus oikealla selaimella. Tyypillisiä tilanteita: kirjautumisvirta, tapahtumanluonti-flow, monikieliset näkymät.

## Asennus React+Vite-projektiin

```bash
npm init playwright@latest
# Valitse: TypeScript, tests/e2e, Chromium
```

tsconfig.json — lisää testi-kansio:
```json
{ "include": ["src", "tests/e2e"] }
```

## Projektirakenne

```
tests/
  e2e/
    fixtures/           # jaetut test.extend-fixturet
    pages/              # sivuobjektit (Page Objects)
    auth.setup.ts       # globaali kirjautuminen kerran
    tapahtumat.spec.ts
playwright.config.ts
```

## Supabase-kirjautuminen CI:ssä

Kirjaudu kerran `auth.setup.ts`:ssa, tallenna istunto — muut testit käyttävät sitä:

```typescript
// tests/e2e/auth.setup.ts
import { test as setup } from '@playwright/test';

setup('kirjaudu sisään', async ({ page }) => {
  await page.goto('/login');
  await page.fill('[name=email]', process.env.TEST_EMAIL!);
  await page.fill('[name=password]', process.env.TEST_PASSWORD!);
  await page.click('button[type=submit]');
  await page.waitForURL('/dashboard');
  await page.context().storageState({ path: 'tests/e2e/.auth/user.json' });
});
```

```typescript
// playwright.config.ts (oleellinen osa)
export default defineConfig({
  projects: [
    { name: 'setup', testMatch: /auth\.setup\.ts/ },
    {
      name: 'chromium',
      use: { storageState: 'tests/e2e/.auth/user.json' },
      dependencies: ['setup'],
    },
  ],
  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:5173',
    reuseExistingServer: !process.env.CI,
  },
});
```

## Fixtures vs. Page Objects

Pieniin projekteihin: `test.extend` -fixturet (automaattinen siivous).  
Isoihin projekteihin: yhdistä molemmat — Page Object UI-abstraktioon, fixture kytkentään.

```typescript
// tests/e2e/fixtures/tapahtumat.fixture.ts
import { test as base } from '@playwright/test';
import { TapahtumatPage } from '../pages/TapahtumatPage';

export const test = base.extend<{ tapahtumatPage: TapahtumatPage }>({
  tapahtumatPage: async ({ page }, use) => {
    const p = new TapahtumatPage(page);
    await p.goto();
    await use(p);
  },
});
```

## CI (GitHub Actions)

```yaml
- name: Asenna Playwright-selaimet
  run: npx playwright install --with-deps chromium

- name: Käynnistä Supabase (lokaali)
  run: npx supabase start

- name: Aja E2E-testit
  run: npx playwright test
  env:
    TEST_EMAIL: ${{ secrets.TEST_EMAIL }}
    TEST_PASSWORD: ${{ secrets.TEST_PASSWORD }}

- name: Lataa raportti artifaktiksi
  uses: actions/upload-artifact@v4
  if: always()
  with:
    name: playwright-report
    path: playwright-report/
```

## Tärkeimmät säännöt 2026

- Ei `waitForTimeout` — käytä Playwrightin auto-waiteja
- `failOnFlakyTests: true` CI:ssä
- Testaa localhostia vasten, ei stagingiin — ei sivuvaikutuksia
- Käytä `merge-reports` isommissa suites (sharding)

## Lähteet

- https://playwright.dev/docs/best-practices
- https://playwright.dev/docs/auth
- https://mokkapps.de/blog/login-at-supabase-via-rest-api-in-playwright-e2e-test
