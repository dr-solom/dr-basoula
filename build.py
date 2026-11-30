#!/usr/bin/env python3
"""Build data/<book>.json from authored Arabic content + English text pulled from the PDF."""
import glob, json, os, re, subprocess, sys, importlib.util, pymupdf

ROOT = '/downloads/med'
PDFS = {
    'phys': '/downloads/file-cdad0614.pdf',
    'histo': '/downloads/file-12829adc.pdf',
    'pubh': '/downloads/file-0d41cb80.pdf',
    'res': '/downloads/file-2ce8a52e.pdf',
    'pharm': '/downloads/file-6386b108.pdf',
    'micro': '/downloads/file-9654c9eb.pdf',
    'biochem': '/downloads/file-749d9b17.pdf',
    'parasit': '/downloads/file-7543b350.pdf',
    'anatomy': '/downloads/file-d96a3258.pdf',
    'histol': '/downloads/file-a03b8cc1.pdf',
}
FIGMAN = json.load(open(f'{ROOT}/fig/manifest.json'))

DROP = re.compile(r'^(pg\.?\s*\d+|\d{1,3}|Page \d+|.{0,3})$')


_DOCS = {}


def _doc(book):
    if book not in _DOCS:
        _DOCS[book] = pymupdf.open(PDFS[book])
    return _DOCS[book]


def clean(book, a, b, drop_headers=()):
    doc = _doc(book)
    paras = []
    for pno in range(a - 1, min(b, doc.page_count)):
        page = doc[pno]
        H = page.rect.height
        blocks = page.get_text('blocks')
        blocks.sort(key=lambda bl: (round(bl[1] / 6), bl[0]))
        for bl in blocks:
            x0, y0, x1, y1, txt = bl[0], bl[1], bl[2], bl[3], bl[4]
            if not txt.strip():
                continue
            if y1 < H * 0.055 or y0 > H * 0.945:
                continue
            txt = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', txt)
            txt = txt.replace('\u27a2', '\u2022').replace('\u25aa', '\u2022').replace('\u2756', '\u2022')
            txt = txt.replace(' \u00e0 ', ' \u2192 ')
            txt = re.sub(r'[\ue000-\uf8ff]', '\u2022', txt)
            for part in re.split(r'(?=➢)|(?=[•▪❖])|(?=\b\d{1,2}-\s)', txt):
                t = ' '.join(part.split())
                if len(t) < 2:
                    continue
                if re.fullmatch(r'(pg\.?\s*)?\d{1,3}', t, re.I):
                    continue
                if re.fullmatch(r'(chapter|lecture|part)[^0-9]{0,3}\d+[^0-9]{0,2}', t, re.I):
                    continue
                if any(t.lower().startswith(h.lower()) and len(t) < len(h) + 25 for h in drop_headers):
                    continue
                paras.append(t)
    return paras


def build(book):
    spec_path = f'{ROOT}/src/{book}.py'
    s = importlib.util.spec_from_file_location('m', spec_path)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    CH = m.BOOK
    figs_by_page = {}
    for f in FIGMAN.get(book, []):
        figs_by_page.setdefault(f['page'], []).append(f)

    # English translations of authored Arabic blocks: src/en/<book>.json keyed "chapterId:sectionIndex"
    ENX = {}
    for ef in sorted(glob.glob(f'{ROOT}/src/en/{book}*.json')):
        ENX.update(json.load(open(ef, encoding='utf-8')))

    chapters = []
    for ci, ch in enumerate(CH['chapters'], 1):
        secs = []
        seen = set()
        figs_shown = set()
        for si, sec in enumerate(ch['sections'], 1):
            a, b = sec.get('pages', [ch['pages'][0], ch['pages'][1]])
            en = clean(book, a, b, m.HEADERS)
            en_blocks = []
            for _p in en:
                _t = _p.strip()
                if not _t:
                    continue
                if _t in seen:
                    continue
                seen.add(_t)
                _li = re.match(r'^(?:\d{1,2}\s*[-.)]\s*|[\u2022\-\u2013]\s*)(.+)$', _t)
                if _li:
                    if en_blocks and en_blocks[-1].get('ul') is not None:
                        en_blocks[-1]['ul'].append(_li.group(1).strip())
                    else:
                        en_blocks.append({'ul': [_li.group(1).strip()]})
                else:
                    en_blocks.append({'p': _t})
            figs = []
            caps = sec.get('figcaps', {})
            for p in range(a, b + 1):
                if str(p) in caps and not caps[str(p)]:
                    continue
                for f in figs_by_page.get(p, []):
                    if (p, f['file']) in figs_shown:
                        continue
                    figs_shown.add((p, f['file']))
                    figs.append({'src': f['file'], 'page': p,
                                 'cap_ar': caps.get(str(p)) or ch.get('figcaps', {}).get(str(p)) or f'رسمة من الكتاب (ص {p})'})
            _x = ENX.get(f"{ch.get('id', f'c{ci}')}:{si-1}", {})
            secs.append({
                'h_ar': sec['h_ar'], 'h_en': _x.get('h_en') or sec.get('h_en', ''),
                'lead_en': _x.get('lead_en', ''),
                'tip_en': _x.get('tip_en', ''),
                'key_en': _x.get('key_en', ''),
                'lead_ar': sec.get('lead_ar', ''),
                'ar': sec.get('ar', []),
                'en': en,
                'en_blocks': en_blocks,
                'figs': figs,
                'tip_ar': sec.get('tip_ar', ''),
                'key_ar': sec.get('key_ar', ''),
            })
        chapters.append({
            'id': ch.get('id', f'c{ci}'),
            'title_ar': ch['title_ar'], 'title_en': ch.get('title_en', ''),
            'pages': f"{ch['pages'][0]}–{ch['pages'][1]}",
            'sections': secs,
            'quiz': ch.get('quiz', []),
        })

    # ---- enrichment: Arabic translation + per-option reasons (authored separately) ----
    enr = {}
    for ef in sorted(glob.glob(f'{ROOT}/src/enrich/{book}*.json')):
        enr.update(json.load(open(ef, encoding='utf-8')))
    if enr:
        for ch in chapters:
            for i, q in enumerate(ch['quiz']):
                add = enr.get(f"{ch['id']}:{i}")
                if add:
                    q.update(add)

    out = {
        'id': book,
        'title_ar': CH['title_ar'], 'title_en': CH['title_en'],
        'source_note': CH.get('source_note', ''),
        'chapters': chapters,
        'exams': CH.get('exams', []),
    }
    path = f'{ROOT}/data/{book}.json'
    json.dump(out, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))

    # ---- per-book site folder from templates ----
    books = json.load(open(f'{ROOT}/data/books.json'))['books']
    info = next((b for b in books if b['id'] == book), {})
    sitedir = f'{ROOT}/{book}'
    os.makedirs(sitedir, exist_ok=True)
    import shutil
    shutil.copy(path, f'{sitedir}/data.json')
    subs = {'__BOOK__': book, '__TITLE__': out['title_ar'],
            '__COLOR__': info.get('color', '#1f6b4f'), '__EN__': out['title_en'], '__V__': '8'}
    for tpl in ('index', 'chapter', 'exam', 'mistakes'):
        html = open(f'{ROOT}/tpl/{tpl}.html', encoding='utf-8').read()
        for k, v in subs.items():
            html = html.replace(k, v)
        open(f'{sitedir}/{tpl}.html', 'w', encoding='utf-8').write(html)
    prog = open(f'{ROOT}/tpl/progress.html', encoding='utf-8').read()
    for k, v in subs.items():
        prog = prog.replace(k, v)
    open(f'{ROOT}/progress.html', 'w', encoding='utf-8').write(prog.replace('__P__', './'))
    open(f'{sitedir}/progress.html', 'w', encoding='utf-8').write(prog.replace('__P__', '../'))
    nsec = sum(len(c['sections']) for c in chapters)
    nq = sum(len(c['quiz']) for c in chapters) + sum(len(e['qs']) for e in out['exams'])
    nfig = sum(len(s['figs']) for c in chapters for s in c['sections'])
    print(f'{book}: {len(chapters)} chapters, {nsec} sections, {nq} questions, {nfig} figures, {os.path.getsize(path)//1024} KB')
    allq = [q for c in chapters for q in c['quiz']]
    n_ar = sum(1 for q in allq if q.get('q_ar'))
    n_wrong = sum(1 for q in allq if q.get('wrong_ar') and len(q['wrong_ar']) >= len(q['opts']) - 1)
    print(f'   schema: {n_ar}/{len(allq)} questions have Arabic translation, {n_wrong}/{len(allq)} have per-option reasons')


if __name__ == '__main__':
    for b in sys.argv[1:]:
        build(b)
