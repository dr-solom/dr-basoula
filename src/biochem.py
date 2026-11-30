# -*- coding: utf-8 -*-
import importlib.util as _ilu, os as _os

HEADERS = ['Medical Biochemistry 1']

BOOK = {
 'title_ar': 'الكيمياء الحيوية الطبية',
 'title_en': 'Medical Biochemistry 1',
 'source_note': 'المصدر: Medical Biochemistry 1 — Prof. Amany Youssef Elkazaz وDr. Safinaz Hamdy El Khoulany، كلية الطب، 2026-2027.',
 'color': '#8a5a44',
 'chapters': [],
}

def _load(fn):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fn)
    if not _os.path.exists(path):
        return None
    spec = _ilu.spec_from_file_location('_biochem_' + fn, path)
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CHAPTER

for _i in range(1, 30):
    _c = _load(f'biochem_c{_i}.py')
    if _c:
        BOOK['chapters'].append(_c)
