# -*- coding: utf-8 -*-
import importlib.util as _ilu, os as _os

HEADERS = ['Introduction to parasitology', 'Classification of Helminths',
           'Classification of helminths', 'Medical Entomology', 'Classification of Protozoa']

BOOK = {
 'title_ar': 'الطفيليات',
 'title_en': 'Introduction to Parasitology',
 'source_note': 'المصدر: Introduction to Parasitology — Dr. Maha Alabbassy، كلية الطب، 2026-2027.',
 'color': '#5f7a4a',
 'chapters': [],
}


def _load(fn):
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fn)
    if not _os.path.exists(path):
        return None
    spec = _ilu.spec_from_file_location('_parasit_' + fn, path)
    m = _ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CHAPTER


for _i in range(1, 25):
    _c = _load(f'parasit_c{_i}.py')
    if _c:
        BOOK['chapters'].append(_c)
