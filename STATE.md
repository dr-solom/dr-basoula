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
| phys | 9 | 40 | 154 | 76 | live |
| histo | 6 | 22 | 82 | 30 | live |
| res | 11 | 37 | 160 | 15 | live |
| anatomy | 9 | 40 | 155 | 155 | live (c1-c9 complete) |
| pubh, histol, micro, pharm, parasit, biochem | — | — | — | — | not started |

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
1. pubh (12 chapters). Chapter map in `work/pubh_map.md`; extracted text in `work/pubh.txt`.
   Text for the other five books is already extracted: `work/{histol,micro,pharm,parasit,biochem}.txt`.
2. Author `src/<book>.py` chapter by chapter (same shape as `src/res.py`), build, generate audio scripts,
   add `src/en/<book>.json` tips, push, verify live.
3. Book order: pubh → histol → micro → pharm → parasit → biochem.

## Open items
- Six remaining books (content + Arabic/English audio scripts as each is built).
- Mistakes page: English explanation not stored per mistake yet (only Arabic `exp`).
