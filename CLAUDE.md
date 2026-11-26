# salokommunikasjon.no

Statisk nettsted for SALO Kommunikasjon. Generert av en egen Python-bygger.

## Struktur
- `bygg/` – kildefilene. All endring skjer her, aldri i generert HTML.
  - `innhold.py` (sider, caser, tjenester, Perspektiver-oversikt og «SALO i mediene»)
  - `artikler.py` (artiklene under Perspektiver)
  - `bygg.py` (maler, JSON-LD, sitemap, vercel.json)
  - `redirects.py` (omdirigeringer fra gamle Wix-adresser)
  - `verktoy.py` (bilder), `lagforhandsvisning.py` (forhåndsvisning i én fil)
  - `bilder/` publiseres i sin helhet, `kilder/` (originaler) publiseres ikke
- Roten av repoet – de ferdige sidene som Vercel publiserer.
- `.vercelignore` holder `bygg/` og denne filen utenfor nettstedet.

## Arbeidsflyt
1. Endre i `bygg/`.
2. `cd bygg && python3 bygg.py` → skriver til `/home/claude/nettsted`.
3. Kopier resultatet til roten: `cp -r /home/claude/nettsted/. /home/claude/salo/`.
4. Kontroller endringen med `git diff --stat` – bare forventede filer skal endres.
5. Commit og push til `main`. Vercel publiserer automatisk.
6. Ved bildeendringer: `python3 verktoy.py lett` før forhåndsvisning (se `bygg/LES-MEG.txt`).

## Låste rammer
- Design (låst juli 2026): Obys-inspirert arkivestetikk. Fonter: Courier Prime, Newsreader, IBM Plex Mono, lokalt i `assets/fonter/`.
- Navigasjon: Tjenester · Hvorfor Salo · Arbeid · Spørsmål · Om oss.
- Ikke legg til Innsikt/blogg-seksjon uten eksplisitt beskjed fra Ole.
- Formspree-endepunkt `xqpzzpql`, Plausible, Vimeo med klikk-for-å-laste og `dnt=1`.
- Delebilder (og:image) er 1200×630; tekst må holde seg innenfor øverste 534 px.
- Vercel-redirects: bruk regex-formen `:sti(.*)`, ikke `:slug*`.
