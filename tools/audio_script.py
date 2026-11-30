#!/usr/bin/env python3
"""Build clean spoken-Arabic scripts per section from data/<book>.json.

Usage: python3 tools/audio_script.py <book> [outdir]
Writes <book>_c<N>_s<M>_p<K>.txt (each < 4000 chars) plus a manifest.tsv.
"""
import json, os, re, sys

MAX_AR = 1990
MAX_EN = 2290
MAX = MAX_AR

def strip_tags(t):
    t = re.sub(r'<br\s*/?>', ' ', t)
    t = re.sub(r'<[^>]+>', '', t)
    return t

def clean(t):
    t = strip_tags(t or '')
    t = t.replace('&nbsp;', ' ').replace('&amp;', 'و')
    # drop latin runs (terms, page refs, "EN") but keep digits/arabic
    t = re.sub(r'[A-Za-z][A-Za-z0-9\.\-\'’/]*', ' ', t)
    # drop bracketed latin leftovers and empty parens
    t = re.sub(r'[\(\)\[\]\{\}«»"“”]', ' ', t)
    t = re.sub(r'[•▪◆◂▸►▶✓✔✗✘←→↩️🔊📈🏠✚*_#|/\\]', ' ', t)
    t = re.sub(r'\s*·\s*', ' ، ', t)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\s+([،.!؟:؛])', r'\1', t)
    t = re.sub(r'([،:؛])\s*([،:؛])+', r'\1', t)
    t = re.sub(r'\.{2,}', '.', t)
    return t.strip(' ،.-')

def sentences(t):
    parts = re.split(r'(?<=[.!؟])\s+|\s*[؛;]\s*', t)
    return [p.strip() for p in parts if p and len(p.strip()) > 1]

def collect(sec):
    """Ordered spoken blocks for one section."""
    out = []
    h = clean(sec.get('h_ar'))
    if h: out.append(h + '.')
    lead = clean(sec.get('lead_ar'))
    if lead: out.append(lead)
    hh_ar = (sec.get('h_ar') or '').strip()
    for item in sec.get('ar') or []:
        if isinstance(item, str):
            it = item.strip()
            if hh_ar and it.startswith(hh_ar): it = it[len(hh_ar):].lstrip(' .,:')
            c = clean(it)
            if c: out.append(c)
        elif isinstance(item, dict):
            if item.get('h'):
                c = clean(item['h'])
                if c: out.append(c + ':')
            if item.get('ul'):
                for li in item['ul']:
                    c = clean(li)
                    if c: out.append(c)
            if item.get('key'):
                c = clean(item['key'])
                if c: out.append(c)
    for f in sec.get('figs') or []:
        cap = clean(f.get('cap_ar') or '')
        # strip a leading figure label so it reads as a sentence about the content
        cap = re.sub(r'^(ال)?(شكل|صورة|رسم)\s*[^:]{0,24}:\s*', '', cap)
        if cap and len(cap) > 12: out.append(cap)
    key = clean(sec.get('key_ar'))
    if key: out.append(key)
    tip = clean(sec.get('tip_ar'))
    if tip: out.append(tip)
    return out

def clean_en(t):
    t = strip_tags(t or '')
    t = re.sub(r'(\w)-\s+(\w)', r'\1\2', t)     # rejoin hyphenated line breaks
    t = t.replace('&nbsp;', ' ').replace('&amp;', 'and')
    t = re.sub(r'[\u0600-\u06FF]+', ' ', t)          # drop any Arabic
    # symbols that a narrator cannot read
    t = (t.replace('\u2192\u2193', ' decreases ').replace('\u2193\u2192', ' decreases ')
          .replace('\u2192\u2191', ' increases ').replace('\u2191\u2192', ' increases ')
          .replace('\u2193', ' decreases ').replace('\u2191', ' increases ')
          .replace('\u2192', ' leads to ').replace('\u2265', ' greater than or equal to ')
          .replace('\u2264', ' less than or equal to ').replace('\u00b1', ' plus or minus ')
          .replace('\u00b5', 'micro').replace('%', ' percent ')
          .replace('&', ' and ').replace('=', ' equals ').replace('\u00ae', ' '))
    t = re.sub(r'\bN\.B\.?\)?', 'Note:', t)
    t = re.sub(r'\be\.g\.', 'for example', t)
    t = re.sub(r'\bi\.e\.', 'that is', t)
    t = re.sub(r'\b\d+\s*Medical Biochemistry\s*\d+\.?', ' ', t)
    t = re.sub(r'\bILOs?\b\.?', 'Learning objectives', t)
    t = re.sub(r'\blon\b', 'Ion', t)
    t = re.sub(r'\blodide\b', 'Iodide', t)
    t = re.sub(r'[•▪◆◂▸►▶✓✔✗✘←→↩️🔊📈🏠✚*_#|\\]', ' ', t)
    t = re.sub(r'\s*·\s*', ', ', t)
    t = re.sub(r'\(?\bpp?\.\s*\d+[\-–]?\d*\)?', ' ', t)   # page refs
    t = re.sub(r'\bFig(ure)?\.?\s*\d+[\-–]?\d*\s*[:.]?', ' ', t, flags=re.I)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\s+([,.;:!?])', r'\1', t)
    t = re.sub(r'\.{2,}', '.', t)
    if len(t) > 200:
        t = re.sub(r'(?<=[a-z0-9])\s+(?=[A-Z][a-z])', ', ', t)
    def split_run(text, limit=240):
        res = []
        while len(text) > limit:
            window = text[:limit]
            cut = max(window.rfind(', '), window.rfind(' which '), window.rfind(' and '), window.rfind(' that '), window.rfind('; '))
            if cut < 80: cut = window.rfind(' ')
            if cut < 40: break
            res.append(text[:cut].strip()); text = text[cut:].lstrip(' ,;')
        res.append(text)
        return res
    segs = []
    for c in t.split('. '):
        segs.extend(split_run(c) if len(c) > 240 else [c])
    t = '. '.join(segs)
    t = re.sub(r'\s+([,.;:!?])', r'\1', t)
    return t.strip(' ,.-')

def collect_en(sec):
    out = []
    h = clean_en(sec.get('h_en'))
    if h: out.append(h + '.')
    lead = clean_en(sec.get('lead_en'))
    if lead: out.append(lead)
    def dedupe(x):
        hh = (sec.get('h_en') or '').strip()
        if hh and x.strip() == hh: return ''
        if hh and x.strip().startswith(hh):
            return x.strip()[len(hh):].lstrip(' .,:')
        return x
    for b in sec.get('en_blocks') or []:
        if b.get('p'):
            c = clean_en(dedupe(b['p']))
            if c: out.append(c)
        if b.get('ul'):
            for li in b['ul']:
                c = clean_en(dedupe(li))
                if c: out.append(c)
    for f in sec.get('figs') or []:
        cap = clean_en(f.get('cap_en') or '')
        cap = re.sub(r'^(the\s+)?(figure|fig\.|image)\s*[^:]{0,20}:\s*', '', cap, flags=re.I)
        if cap and len(cap) > 15: out.append(cap)
    key = clean_en(sec.get('key_en'))
    if key: out.append(key)
    tip = clean_en(sec.get('tip_en'))
    if tip: out.append(tip)
    return out

def pack(blocks, MAX=MAX_AR):
    """Join blocks into parts under MAX chars, splitting long blocks by sentence."""
    parts, cur = [], ''
    def push(s):
        nonlocal cur
        if not s: return
        if cur and not re.search(r'[.!؟,;:]$', cur):
            cur = cur + '.'
        if cur and len(cur) + 1 + len(s) > MAX:
            parts.append(cur); cur = s
        else:
            cur = (cur + ' ' + s).strip() if cur else s
    for b in blocks:
        if len(b) <= MAX:
            push(b)
        else:
            for s in sentences(b):
                while len(s) > MAX:
                    cut = s.rfind(' ', 0, MAX)
                    if cut < 200: cut = MAX
                    push(s[:cut].strip()); s = s[cut:].strip()
                push(s)
    if cur: parts.append(cur)
    return parts

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    EN = '--en' in sys.argv
    book = args[0]
    suffix = '_en' if EN else ''
    outdir = args[1] if len(args) > 1 else f'/tmp/scripts/{book}{suffix}'
    os.makedirs(outdir, exist_ok=True)
    data = json.load(open(f'/downloads/med/{book}/data.json', encoding='utf-8'))
    rows, total_chars, total_parts = [], 0, 0
    for ci, ch in enumerate(data['chapters'], 1):
        for si, sec in enumerate(ch['sections'], 1):
            parts = pack(collect_en(sec) if EN else collect(sec), MAX_EN if EN else MAX_AR)
            for pi, p in enumerate(parts, 1):
                name = f'{book}_c{ci}_s{si}_p{pi}{suffix}.txt'
                with open(os.path.join(outdir, name), 'w', encoding='utf-8') as f:
                    f.write(p + '\n')
                rows.append((name, ci, si, pi, len(p), sec.get('h_ar', '')))
                total_chars += len(p); total_parts += 1
    with open(os.path.join(outdir, 'manifest.tsv'), 'w', encoding='utf-8') as f:
        f.write('file\tchapter\tsection\tpart\tchars\theading\n')
        for r in rows:
            f.write('\t'.join(str(x) for x in r) + '\n')
    secs = sum(len(c['sections']) for c in data['chapters'])
    # ~14 arabic chars per second of natural speech, 48 kbps mono = 6 KB/s
    est_min = total_chars / 14 / 60
    print(f'{book}{suffix}: {secs} sections -> {total_parts} files, {total_chars} chars, ~{est_min:.0f} min audio, ~{total_chars/14*6/1024:.1f} MB mp3')
    big = [r for r in rows if r[4] > (MAX_EN if EN else MAX_AR)]
    if big: print('OVER LIMIT:', big)

if __name__ == '__main__':
    main()
