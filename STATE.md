# STATE — الطب في الجيب مع د/بسوله

## Status (2026-11-30)
Style: FINAL and user-approved — calm academic-medical. Warm paper ground #f6f3ea (light default),
cards #fffdf8, ink #1b2a38, navy #1d3a54, sage #4a7a63, teal #2f6b73, clay #a3523f for wrong.
Dark mode = navy #0f1a24 / cards #172734 / sage #7fae95. Body font IBM Plex Sans Arabic 17px/1.85,
headings Cairo 800, English stems Inter. Blood theme and notebook look removed.
Theme boot default is 'light' in tpl/*.html, root *.html and assets/app.js.
Book spine colors in data/books.json recolored to sage/teal/steel/plum/ochre/navy family.

## Books built (python3 build.py <id>)
- phys: 9 ch, 40 sec, 154 q, 76 fig, 284 KB — COMPLETE (plan 9 sections)
- histo: 6 ch, 22 sec, 82 q, 30 fig, 136 KB — COMPLETE (plan 6)
- res: 11 ch, 37 sec, 160 q, 15 fig, 288 KB — COMPLETE (plan 16, exceeded)
- anatomy: 6 ch, 22 sec, 106 q, 93 fig, 173 KB — IN PROGRESS. Done: c1 terms/movements,
  c2 skeletal, c3 articular, c4 muscular, c5 nervous system, c6 skull (7 sections, 15 q).
  Remaining: c7 meninges & dural sinuses (PDF 95-117), c8 face/scalp/mastication muscles (118-133),
  c9 neck triangles (134-157).
- Not started: pubh (149p), histol (168p), micro (182p), pharm (165p), parasit (176p), biochem (359p).

## Pipeline
src/<book>.py (HEADERS + BOOK dict) -> build.py -> data/<book>.json + <book>/{index,chapter,exam,mistakes}.html
Section keys: h_ar, h_en, pages, lead_ar, ar[], tip_ar, figcaps, figs(auto).
Quiz keys: q, opts, a, q_ar, exp_ar, wrong_ar[] ('' at correct index), exp_en.
Figure extraction: fig/manifest.json per page; figcaps maps page -> Arabic caption; '' suppresses.
Insert new chapters with: find last "\n ],\n}" in src/<book>.py and splice before it.

## Page maps
res: p3-7 intro, p8-13 aim/objectives/FINER, p14-16 lit review, p17-20 variables, p22-34 sampling,
p35-43 study designs, p44-49 cross-sectional, p50-54 questionnaire, p55-59 protocol, p60-64 ethics,
p65-67 references, p69-114 question bank (excluded).
histo: p2-7 intro, p8-17 cell injury, p18-24 necrosis, p25-26 apoptosis, p27-37 accumulations,
p38-44 tumours, p45-56 MCQ bank (excluded).
anatomy: p4-14 terms, p15-20 skeletal, p22-29 articular, p30-38 muscular, p40-48 nervous,
p49-94 skull, p95-117 meninges, p118-133 face muscles, p134-157 neck.

## Publishing — LIVE (2026-11-30 06:30)
URL: https://dr-solom.github.io/dr-basoula/  (repo dr-solom/dr-basoula, Pages from main / root)
Route: cloud browser on github.com (config-h, signed in as @dr-solom). For each publish: create a
classic token with `repo` scope (Settings > Developer settings > Tokens (classic), note "temp
basoula push N"), then from the workspace box:
  git add -A && git commit -m "..." && git push https://dr-solom:TOKEN@github.com/dr-solom/dr-basoula.git main
then DELETE the token (Settings > Tokens > Delete > "I understand, delete this token"). Never print
the token in a report. GitHub sudo "Confirm access" appears sometimes: use "Send a code via email"
(goes to dreslamwesem@gmail.com, connected gmail) and type the code.
Workspace box blocks `git remote` changes: push with the full URL instead, no remote needed.
Pages rebuild takes ~40-60s after a push; verify by loading the page in the cloud browser.
`tools web_fetch` returns CRAWL_NOT_FOUND for this site — use the cloud browser to verify.
Root files: index.html (home), progress.html (progress + code export/import), assets/, data/, fig/,
img/, and one folder per book. data/index.json (mkindex.py) is the small summary home/progress read.
Assets are cache-busted with ?v=N (build.py subs '__V__'); bump N when app.js/style.css changes.
Run `python3 mkindex.py` after every build batch.
