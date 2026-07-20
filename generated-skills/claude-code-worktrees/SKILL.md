# claude-code-worktrees

Rinnakkaiset git-työtilat Claude Code -agentille — eristetyt haarat saman repon samanaikaiselle kehitykselle.

## Milloin käytät

- Kehität useaa ominaisuutta samaan repoon samanaikaisesti
- Haarat eivät saa törmätä toistensa tiedostomuutoksiin
- Haluat Claude Coden pyörivän 3–5 tehtävässä yhtä aikaa (`claude -w` flag)
- Tilanne: "jatketaan eri ominaisuutta keskeyttämättä käynnissä olevaa"

## Peruskäyttö

```bash
# Luo worktree ja aloita Claude-sessio siinä
claude --worktree featurea   # tai -w

# Claude Code -työkalut: EnterWorktree ja ExitWorktree
# Agentti siirtyy automaattisesti .claude/worktrees/<n>/ alle
```

## Miten worktree eroaa rinnakkaisesta sessiosta

| | Worktree | Rinnakkainen sessio |
|---|---|---|
| Tiedostoeristys | Kyllä (oma hakemisto) | Ei |
| Haara | Oma git-haara | Sama haara |
| Käyttö | Samanaikaiset featuret | Eri kontekstit |

Worktrees = **tiedostokonfliktien esto**. Sessiot = **kontekstin jako**.

## Tyypillinen työnkulku

```bash
# 3 samanaikaista tehtävää
claude -w feat/kirjautuminen
claude -w feat/ilmoitukset
claude -w fix/kalenteri-bugi

# Jokainen saa oman haaran ja työkansion
# .claude/worktrees/1/, .claude/worktrees/2/, .claude/worktrees/3/
```

Claude Code hoitaa `git worktree add` automaattisesti.

## Rajoitukset — muista nämä

- **Tietokannat eivät eristä**: sama paikallinen DB kaikille → ei rinnakkaisia migraatioita
- **Ympäristömuuttujat jaetaan**: sama `.env`, muuta varoen
- **Max 3–5 samanaikaista** sujuvasti (yli 5 vaikeaa valvoa)
- **Siivoa vanhat**: `git worktree list` ja `git worktree remove` mergattujen jälkeen

## Supabase + worktree (Pukkari-projekti)

```bash
# Turvallinen: eri taulut eri worktreissä
claude -w feat/presence-tracking   # uusi taulu: presence
claude -w feat/push-ilmoitukset    # uusi taulu: notifications

# Vaarallinen: sama taulu molemmissa
# → tee migraatiot peräkkäin, ei rinnakkain
```

## Hyödylliset komennot

```bash
git worktree list          # listaa kaikki aktiiviset
git worktree add ../haara haara-nimi  # manuaalinen luonti
git worktree remove polku  # poisto mergen jälkeen
git worktree prune         # siivoa vanhat viittaukset
```

## Katso myös

- Claude Code Desktop rinnakkaiset sessiot → `claude-code-desktop`
- Git workflow ja PR-prosessi → `git-tyonkulut`
- E2E-testit CI:ssä → `e2e-testaus-playwright`
