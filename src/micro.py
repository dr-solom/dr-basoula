# -*- coding: utf-8 -*-
import importlib.util as _ilu, os as _os

HEADERS = ['Module 1: Introduction to Medicine', 'Module 2: Man, and Environment', 'Module 3: Nutrition and Metabolism']

BOOK = {
 'title_ar': 'الميكروبيولوجيا الطبية والمناعة',
 'title_en': 'Medical Microbiology & Immunology',
 'source_note': 'المصدر: Medical Microbiology and Immunology — د. هبة أحمد، كلية الطب، 2026-2027.',
 'color': '#2b6b7a',
 'chapters': [],
}


def _load(fn):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fn)
    if not _os.path.exists(path):
        return None
    spec = _ilu.spec_from_file_location('_micro_' + fn, path)
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CHAPTER


for _i in range(1, 20):
    _c = _load(f'micro_c{_i}.py')
    if _c:
        BOOK['chapters'].append(_c)
