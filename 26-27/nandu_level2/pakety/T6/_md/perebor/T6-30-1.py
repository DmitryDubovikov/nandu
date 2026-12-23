"""T6-30-1: снежинка, 6 кружков, 10 отрезков, 4 цвета — полный перебор 4^6."""
from itertools import product
from collections import Counter
E = [(1,2),(2,3),(3,4),(4,1),(5,1),(5,2),(5,3),(5,4),(6,1),(6,2)]
C = 'КСЗЖ'
def cnt(vs, edges, col=C, cond=lambda c: True):
    r = []
    for t in product(col, repeat=len(vs)):
        c = dict(zip(vs, t))
        if all(c[a] != c[b] for a, b in edges) and cond(c): r.append(c)
    return r
full = cnt(range(1, 7), E)
print('N =', len(full))
E5 = [e for e in E if 6 not in e]
five = cnt(range(1, 6), E5)
print('раскрасок 1–5 =', len(five))
print('цветов для 6 при каждой раскраске 1–5:', Counter(sum(all(x != c[v] for v in (1, 2)) for x in C) for c in five))
print('цвет 5 → раскрасок круга:', dict(Counter(c[5] for c in five)))
for x in C:
    w = [c for c in five if c[5] == x]
    print(' 5 =', x, '| 1 и 3 одного цвета', sum(c[1] == c[3] for c in w), '| разного', sum(c[1] != c[3] for c in w))
print('список при 5 = Ж (1, 3 → цвета 2; цвета 4):')
for a, d in product('КСЗ', repeat=2):
    f = [x for x in 'КСЗ' if x not in (a, d)]
    w = [c for c in five if c[5] == 'Ж' and c[1] == a and c[3] == d]
    assert {c[2] for c in w} == set(f) == {c[4] for c in w} and len(w) == len(f) ** 2
    print(' ', a, d, f, f)
R = [(1,2),(2,3),(3,4),(4,1)]
print('ловушка 6 по кружку 1 (без отрезка 6–2):', len(cnt(range(1, 7), [e for e in E if e != (6,2)])))
t2 = len(cnt((1,2,3,4), R[:3], 'КСЗ'))
print('ловушка круг подряд без 4–1:', t2, '→', 4 * t2 * 2)
t3 = len(cnt((1,2,3,4), R))
print('ловушка круг четырьмя цветами:', t3, '→', 4 * t3 * 2)
