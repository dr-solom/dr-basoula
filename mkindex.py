#!/usr/bin/env python3
"""Write data/index.json: tiny per-book summary so home/progress pages load fast."""
import json, os
ROOT = '/downloads/med'
books = json.load(open(f'{ROOT}/data/books.json', encoding='utf-8'))['books']
out = {}
for b in books:
    p = f"{ROOT}/data/{b['id']}.json"
    if not os.path.exists(p):
        continue
    if os.path.exists(f'{ROOT}/.hide_' + b['id']):
        continue
    d = json.load(open(p, encoding='utf-8'))
    out[b['id']] = {
        'chapters': [{'id': c['id'], 'nsec': len(c.get('sections') or []),
                      'nq': len(c.get('quiz') or [])} for c in d['chapters']],
        'exams': [{'id': e['id'], 'n': len(e.get('qs') or [])} for e in (d.get('exams') or [])],
    }
json.dump(out, open(f'{ROOT}/data/index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('index.json', os.path.getsize(f'{ROOT}/data/index.json'), 'bytes,', len(out), 'books')
