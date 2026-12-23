"""Глава 0, пример 1: гирлянда 1–2–3, три цвета."""
from itertools import product
L = {'К': 'СК СЗ ЗК ЗС', 'С': 'КС КЗ ЗК ЗС', 'З': 'КС КЗ СК СЗ'}
ok = [''.join(c) for c in product('КСЗ', repeat=3) if c[0] != c[1] and c[1] != c[2]]
for a, rows in L.items():
    g = [c[1:] for c in ok if c[0] == a]
    print('лампочка 1', a, g, len(g))
    assert g == rows.split() and len(g) == 4
for p in {c[:2] for c in ok}:
    assert sum(c[:2] == p for c in ok) == 2      # у лампочки 3 всегда два цвета
print('N =', len(ok)); assert len(ok) == 12 == 3 * 2 * 2
