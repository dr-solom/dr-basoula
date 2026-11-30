# -*- coding: utf-8 -*-
import importlib.util as _ilu, os as _os

HEADERS = ['1st Block: Introduction', '2nd Block: Man and Environment', '3rd Block: Nutrition and Metabolism']

BOOK = {
 'title_ar': 'علم الأدوية',
 'title_en': 'Pharmacology',
 'source_note': 'المصدر: Pharmacology — 1st year, كلية الطب، 2026-2027.',
 'color': '#7a4b2b',
 'chapters': [],
}


def _load(fn):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fn)
    if not _os.path.exists(path):
        return None
    spec = _ilu.spec_from_file_location('_pharm_' + fn, path)
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CHAPTER


for _i in range(1, 25):
    _c = _load(f'pharm_c{_i}.py')
    if _c:
        BOOK['chapters'].append(_c)
