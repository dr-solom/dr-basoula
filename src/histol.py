# -*- coding: utf-8 -*-
import importlib.util as _ilu, os as _os

HEADERS = ['MODULE 1 INTRODUCTION', 'MODULE 2 MAN, AND ENVIRONMENT', 'MODULE 3 NUTRITION & METABOLISM', 'MODULE 1 MUSCULOSKELETAL']

BOOK = {
 'title_ar': 'الهستولوجيا وبيولوجيا الخلية',
 'title_en': 'Histology & Cell Biology',
 'source_note': 'المصدر: الهستولوجيا وبيولوجيا الخلية — ملزمة الكلية، 2026-2027.',
 'chapters': [],
}


def _load(fn):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fn)
    if not _os.path.exists(path):
        return None
    spec = _ilu.spec_from_file_location('_histol_' + fn, path)
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CHAPTER


for _i in range(1, 15):
    _c = _load(f'histol_c{_i}.py')
    if _c:
        BOOK['chapters'].append(_c)
