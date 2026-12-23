"""Глава 0, пример 3: четыре кнопки по кругу 1–2–3–4, три цвета."""
from itertools import product
W = 'КСЗ'
ok = [c for c in product(W, repeat=4) if all(c[i] != c[(i + 1) % 4] for i in range(4))]
L = {'К': 'СС СЗ ЗС ЗЗ', 'С': 'ЗЗ', 'З': 'СС'}
for a, rows in L.items():
    g = [c[1] + c[3] for c in ok if c[0] == 'К' and c[2] == a]
    print('1 красная, 3', a, g, len(g)); assert g == rows.split()
by1 = {a: sum(c[0] == a for c in ok) for a in W}
print('по цвету кнопки 1:', by1); assert set(by1.values()) == {6}
for a in W:
    for d in W: assert sum(c[0] == a and c[2] == d for c in ok) == (4 if a == d else 1)
print('N =', len(ok)); assert len(ok) == 18
