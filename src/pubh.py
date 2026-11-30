# -*- coding: utf-8 -*-
import importlib.util as _ilu, os as _os

HEADERS = ['Public Health', 'Community Medicine', 'Man and Environment']

BOOK = {
 'title_ar': 'الصحة العامة وطب المجتمع',
 'title_en': 'Public Health & Community Medicine',
 'source_note': 'المصدر: الصحة العامة وطب المجتمع — ملزمة الكلية، 2026-2027.',
 'chapters': [],
}


def _load(fn):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fn)
    if not _os.path.exists(path):
        return None
    spec = _ilu.spec_from_file_location('_pubh_' + fn, path)
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CHAPTER


for _i in range(1, 13):
    _c = _load(f'pubh_c{_i}.py')
    if _c:
        BOOK['chapters'].append(_c)
