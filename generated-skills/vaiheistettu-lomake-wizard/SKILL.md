# vaiheistettu-lomake-wizard

Monivaiheinen wizard-lomake React Hook Form + Zod + Zustand — ehdollinen haarautuminen, tilan pysyvyys vaiheiden välillä, saavutettavuus. Korvaa if-lausekkaiden sekamelska selkeällä vaihe-arkkitehtuurilla.

## Milloin käytät tätä taitoa

- Lomakkeessa yli 3 vaihetta tai ehdollisia kenttiä (vastaus A → näytä kysymys X, vastaus B → ohita)
- Käyttäjä täyttää monimutkaisen rekisteröinnin, arvioinnin tai hakemuslomakkeen
- Tarvitaan selkeä edistymispalkin + siirtymäanimaatio vaiheiden välillä

## Stack 2026

```
React Hook Form — validointi per vaihe
Zod — schema per vaihe (z.pick tai erillinen schema)
Zustand — tila vaiheiden välillä (erityisesti eri reiteilla)
shadcn/ui — Stepper-komponentti + napit
```

Yksinkertaisemmissa tapauksissa: `useMultiStepForm`-custom hook + RHF (ei Zustand-tarvetta).

## Perusarkkitehtuuri

```tsx
// Nosta useForm wizard-juureen — älä luo sitä jokaisessa vaiheessa!
const form = useForm<FullSchema>({ resolver: zodResolver(fullSchema) })

// Vaiheet: laskettu lista arvojen perusteella (ehdollinen haarautuminen)
const activeSteps = allSteps.filter(step => step.condition(form.getValues()))

// Vaihe-validointi: validoi vain nykyinen vaihe
const handleNext = async () => {
  const fields = stepFields[currentStep]
  const valid = await form.trigger(fields)
  if (valid) setCurrentStep(prev => prev + 1)
}
```

## Ehdollinen haarautuminen

```tsx
const allSteps: Step[] = [
  { id: 'yhteystiedot', condition: () => true, fields: ['nimi', 'email'] },
  { id: 'tilanne', condition: () => true, fields: ['tilanne'] },
  { id: 'tyotilanne', condition: (v) => v.tilanne === 'tyoton', fields: ['viimeinenTyopaikka'] },
  { id: 'opiskelija', condition: (v) => v.tilanne === 'opiskelija', fields: ['oppilaitos'] },
  { id: 'yhteenveto', condition: () => true, fields: [] },
]

// Hyppää oikeaan seuraavaan vaiheeseen (ei peräkkäisesti indeksillä)
const activeSteps = allSteps.filter(s => s.condition(form.getValues()))
```

## Tilan pysyvyys

```tsx
// sessionStorage: selain-refresh kestävä
useEffect(() => {
  const saved = sessionStorage.getItem('wizardState')
  if (saved) form.reset(JSON.parse(saved))
}, [])

const handleStepChange = (values: FullSchema) => {
  sessionStorage.setItem('wizardState', JSON.stringify(values))
  setCurrentStep(prev => prev + 1)
}

// Eri reiteilla: Zustand-slice
const useWizardStore = create<WizardState>()(
  persist((set) => ({ data: {}, setData: (d) => set({ data: d }) }), { name: 'wizard' })
)
```

## Saavutettavuus

```tsx
// Edistymispalkki
<ol aria-label="Lomakkeen vaiheet">
  {activeSteps.map((step, i) => (
    <li key={step.id} aria-current={i === currentStep ? 'step' : undefined}>
      {step.label}
    </li>
  ))}
</ol>

// Screen reader -ilmoitukset
<div aria-live="polite" className="sr-only">
  Vaihe {currentStep + 1}/{activeSteps.length}: {activeSteps[currentStep]?.label}
</div>

// Fokus uuteen vaiheeseen
useEffect(() => { firstFieldRef.current?.focus() }, [currentStep])
```

## TypeScript

```tsx
type StepId = 'yhteystiedot' | 'tilanne' | 'tyotilanne' | 'opiskelija' | 'yhteenveto'

const fullSchema = z.object({
  nimi: z.string().min(1),
  email: z.string().email(),
  tilanne: z.enum(['tyoton', 'opiskelija', 'tyossa', 'muu']),
  viimeinenTyopaikka: z.string().optional(),
  oppilaitos: z.string().optional(),
})
type FullSchema = z.infer<typeof fullSchema>

// Per-vaihe validointi
const tyotilanneSchema = fullSchema.pick({ viimeinenTyopaikka: true })
```

## Kirjastot kompleksisille tapauksille

- **Formity** — natiivi haarautuminen, loopit, TS-inferenssi per vaihe
- **rhf-wizard** — yksinkertainen wrapper RHF:n päälle
- **FormFlow** — headless hook, sisäänrakennettu haarautuminen

## Linkit

- [React Hook Form Multi-Step](https://www.buildwithmatija.com/blog/master-multi-step-forms-build-a-dynamic-react-form-in-6-simple-steps)
- [Formity](https://formity.app/)
- [Multi-Step Form Accessibility](https://www.accessibility.chat/articles/multi-step-forms-where-user-experience-and-accessibility-collide)
