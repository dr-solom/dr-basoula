# STATE — dr-basoula study site

Updated: 2026-11-30 06:58 (EET)

## Live
https://dr-solom.github.io/dr-basoula/ — GitHub Pages, repo dr-solom/dr-basoula, branch main.
Last push commit: see `git log --oneline -1` (anatomy ch8-9 + English tips for histo/res/anatomy).

## Publishing route (established, works)
1. In the cloud browser (lease held by this task, signed in as @dr-solom) open
   https://github.com/settings/tokens/new?scopes=repo&description=temp-basoula-push-N
2. Fill the Note field, click Generate token, read the ghp_... value from the page.
3. `git push "https://x-access-token:<token>@github.com/dr-solom/dr-basoula.git" HEAD:main`
4. Delete the token immediately (settings/tokens → Delete → "I understand, delete this token").
5. Wait ~45-60 s for Pages, then verify the live page in the cloud browser.

## Pipeline
- Content: `src/<book>.py` (BOOK dict) + optional `src/anatomy_cN.py` chapters loaded by `src/anatomy.py`.
- Build: `python3 build.py <book>` → `data/<book>.json` + `<book>/{index,chapter,exam,mistakes,progress}.html`.
- Home/progress: `python3 mkindex.py` writes `data/index.json`.
- English tips/keys: `src/en/<book>.json`, keyed `"<chapterId>:<sectionIndex>"` with `tip_en`/`key_en`/`h_en`/`lead_en`.
- Audio scripts: `python3 tools/audio_script.py <book> [--en]` → `/tmp/scripts/<book>[_en]/*.txt` (each < 3800 chars) + manifest.tsv.
- Never hand-edit `data/*.json` or the generated `<book>/*.html`.

## Content status
| book | chapters | sections | questions | figures | notes |
|---|---|---|---|---|---|
| phys | 9 | 40 | 154 | 52 | live |
| histo | 6 | 22 | 82 | 28 | live |
| res | 11 | 37 | 160 | 15 | live |
| anatomy | 9 | 40 | 155 | 135 | live (c1-c9 complete) |
| pubh | 12 | 97 | 243 | 11 | live (complete) |
| histol | 5 chapters | 43 | 114 | 25 | live (c1 microtechniques, c2 staining, c3 karyotype/banding, c4 cell cycle, c5 skin/keratogenesis) |
| micro, pharm, parasit, biochem | — | — | — | — | not started |

Figure counts dropped after the dedupe change in build.py (same page image is no longer repeated in a later section of the same chapter).

## English mode
- Chapter pages: `.ar-only` / `.en-only` / `.i18n` spans; `?lang=en` forces English; body class `lang-en`.
- Chrome localized on home, book index, chapter, exam, mistakes, progress; nav, top bar, back button.
- Stylesheet and scripts are versioned (`?v=N` in build.py `subs['__V__']`); bump when JS/CSS changes.
- English tips exist for all four live books (`src/en/{phys,histo,res,anatomy}.json`).

## Audio (pre-generated mp3)
- User approved natural pre-generated audio. Main generates mp3 (only main can run `speak`).
- Scripts already sent: phys (40), histo (22), res (37), anatomy (40 Arabic / 42 English parts) as zips.
- Pending: mp3 zips from main, then wire "اسمع الشرح" to play `audio/<book>_c<N>_s<M>_p<K>[_en].mp3` with play/pause, speed, progress bar, browser-voice fallback.

## Next run — start here
1. histol: c2 onwards. Module pattern is `src/histol.py` + `src/histol_cN.py` (auto-loads c1..c14).
   Chapter plan from the book's own lecture headings (PDF page starts):
   c1 microtechniques 5-11 (done) · c2 histological staining 16-24 (done) · c3 karyotype & banding 25-35 (done) ·
   c4 cell cycle 42-47 (done) · c5 skin/keratogenesis 52-57 (done; p58-61 are its MCQ bank) · c6 thermoregulation & sensation (skin) 62-72 ·
   c7 protective membranes/epithelia 73-87 · c8 mononuclear phagocyte system 88-91 ·
   c9 cell membrane 100-113 · c10 membranous organelles 115-130 · c11 non-membranous organelles 131-144 ·
   c12 nucleus 145-158. Pages 36-40, 92-98 and 159-168 are pure MCQ/OSPE banks, not content chapters.
   Reference text: `work/histol.txt` (`===== pNN =====` markers = PDF pages). MCQ banks at 159-168 need no chapter.
2. Then micro, pharm, parasit, biochem in that order (parent's order), pushing and verifying per chapter.
3. build.py now dedupes repeated English paragraphs per chapter and duplicate page figures; keep it that way.
4. Still to do after content: English tips for pubh/histol (`src/en/pubh.json`, `src/en/histol.json`),
   audio scripts per book (`tools/audio_script.py`), mp3 wiring when main sends the files.

## Open items
- Six remaining books (content + Arabic/English audio scripts as each is built).
- Mistakes page: English explanation not stored per mistake yet (only Arabic `exp`).
