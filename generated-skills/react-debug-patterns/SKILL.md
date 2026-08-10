# React Debug Patterns

Systemaattinen lähestymistapa React-sovellusten debuggaukseen 2026 — tilan, re-renderöinnin ja komponenttiongelmien jäljitys.

## Milloin käytä

Kun React-komponentti ei päivity odotetusti, feature katoaa muutosten jälkeen, tila ei päivity, tai suorituskyky heikkenee ylimääräisten re-renderöintien takia.

## Perustyökalut 2026

### React DevTools (selainlaajennus)
- **Components-välilehti**: tarkista live props/state/context millä tahansa komponentilla
- **Profiler-välilehti**: flamegraph-visualisointi — tunnistaa mitkä komponentit renderöivät liian usein ja kauanko kestää
- Tärkeää: asenna erikseen Chrome/Firefox-laajennuksena

### React Scan (npm i react-scan)
```js
// main.tsx — kehitysympäristö vain
import { scan } from 'react-scan'
if (import.meta.env.DEV) scan({ enabled: true, log: true })
```
Korostaa automaattisesti liialliset re-renderöinnit ilman manuaalista instrumentointia. Näyttää renderöintilaskurin jokaiselle komponentille.

### Why Did You Render (WDYR)
```bash
npm i @welldone-software/why-did-you-render
```
```js
// wdyr.ts — importtaa ensimmäisenä
import React from 'react'
import whyDidYouRender from '@welldone-software/why-did-you-render'
if (process.env.NODE_ENV === 'development') {
  whyDidYouRender(React, { trackAllPureComponents: true })
}
```
Kirjaa konsoliin tarkalleen miksi komponentti re-renderöi (props muuttui, parent re-renderöi, context muuttui).

## Vianmääritysprosessi

### 1. Feature katosi tai ei toimi
1. Avaa DevTools Components → valitse komponentti
2. Tarkista props ja state manuaalisesti — ovatko arvot odottamia?
3. Katso onko event handler liitetty (onClick, onChange jne.)
4. Tarkista conditionalit — renderöityykö komponentti ollenkaan?

### 2. Tila ei päivity
```js
// Yleisin ongelma: suora mutaatio
state.items.push(item)  // VÄÄRIN — React ei huomaa
setState([...state.items, item])  // OIKEIN — uusi referenssi

// Funktionaalinen päivitys async-operaatioihin
setState(prev => ({ ...prev, count: prev.count + 1 }))
```

### 3. Liialliset re-renderöinnit
**React Scanilla** näet kuka renderöi. Sitten:
```js
// Virhediagnoosi WDYR-viestistä:
// "Re-rendered although props are the same" → lisää React.memo
// "Re-rendered due to hook changes" → tarkista useEffect/useMemo riippuvuudet
// "Re-rendered due to parent" → harkitse komponenttirakenteen jakamista
```

**Inline-objektivaroitus** (yleisin syy):
```jsx
// ONGELMA: uusi objekti joka renderöintikerta
<Component options={{ size: 'lg' }} />

// RATKAISU: vakio ulkopuolella tai useMemo
const OPTIONS = { size: 'lg' }
<Component options={OPTIONS} />
```

### 4. useEffect-ongelmat
```js
// Infinite loop — riippuvuus muuttuu joka renderöinnissä
useEffect(() => {
  setData(transform(items))  // items-muutos → setData → re-render → items-muutos...
}, [items, transform])  // transform-funktio luodaan uudelleen joka renderöinnissä

// Korjaus: useCallback tai siirrä funktio effectin sisään
useEffect(() => {
  const transform = (d) => d.map(...)  // ei riippuvuusongelmaa
  setData(transform(items))
}, [items])
```

### 5. Context-suorituskykyongelmat
```js
// Ongelma: koko konteksti muuttuu → kaikki kuluttajat re-renderöivät
const ctx = useMemo(() => ({ user, settings }), [user, settings])

// Parempi: erillinen konteksti eri tietotyypeille
const UserContext = createContext(null)   // muuttuu harvoin
const UIContext = createContext(null)     // muuttuu usein
```

## Nopea tarkistuslista

- [ ] Asenna React DevTools ja React Scan kehitysympäristöön
- [ ] Tarkista Components-välilehdeltä komponentti-hierarkia ja state
- [ ] Profiloi Profiler-välilehdellä — etsi "hot" komponentit
- [ ] Tarkista inline-objektit/arrayt → sijoita vakioihin tai muistuta useMemo:lla
- [ ] useEffect-riippuvuuslista: eslint-plugin-react-hooks varoittaa puuttuvista
- [ ] Zustand DevTools: kytke päälle DevTools middleware tuotantoon asti

## Virhekoodit ja niiden merkitys

| Virhe | Selitys |
|-------|---------|
| Too many re-renders | Tila päivittyy render-aikana (setState render-funktiossa) |
| Cannot update a component while rendering | Lapsikomponentti päivittää vanhemman tilan suoraan |
| Warning: Each child in a list should have a unique "key" prop | Puuttuva tai epästabili key listassa |
| Cannot read properties of undefined | Asynkroninen data ei saapunut ennen renderöintiä — lisää optional chaining tai loading-tila |
