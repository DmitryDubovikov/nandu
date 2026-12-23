"""T6-70-1: витраж-паутинка, 9 кружков, 12 отрезков, 4 цвета — полный перебор 4^9."""
from itertools import product
from collections import Counter
C = 'КСЗЖ'
HEX = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)]
E = HEX + [(7, 1), (7, 3), (7, 5), (8, 4), (8, 5), (9, 7)]
assert len(E) == 12


def cnt(vs, edges):
    r = []
    for t in product(C, repeat=len(vs)):
        c = dict(zip(vs, t))
        if all(c[a] != c[b] for a, b in edges): r.append(c)
    return r


full = cnt(range(1, 10), E)
print('N =', len(full))
E7 = [e for e in E if max(e) <= 7]
seven = cnt(range(1, 8), E7)
print('раскрасок 1–7 =', len(seven))
free = lambda c, *nb: [x for x in C if all(x != c[v] for v in nb)]
print('цветов для 8:', Counter(len(free(c, 4, 5)) for c in seven), '| для 9:', Counter(len(free(c, 7)) for c in seven))
k = lambda c: len({c[1], c[3], c[5]})
assert {len(free(c, 4, 5)) for c in seven} == {2} and {len(free(c, 7)) for c in seven} == {3}
print('миры 1–7 (цветов у 1, 3, 5):', dict(Counter(map(k, seven))))
print('раскрасок 1, 3, 5 по мирам:', dict(Counter(len(set(t)) for t in product(C, repeat=3))))
for m in (1, 2, 3):
    w = [c for c in seven if k(c) == m]
    odd = {(c[1], c[3], c[5]) for c in w}
    ev = Counter((c[1], c[3], c[5]) for c in {tuple(sorted((v, x) for v, x in c.items() if v != 7)): c for c in w}.values())
    f7 = {len(free(c, 1, 3, 5)) for c in w}
    print(f'мир {m} цв.: 1,3,5 — {len(odd)}; 2,4,6 — {set(ev.values())}; для 7 — {f7}; всего {len(w)}')
    assert len(set(ev.values())) == len(f7) == 1 and len(odd) * max(ev.values()) * max(f7) == len(w)
print('список, кружок 1 красный (1 3 5 | 2 | 4 | 6 | 7 | раскрасок 2, 4, 6):')
for a, b in product(C, repeat=2):
    c = {1: 'К', 3: a, 5: b}
    f = [free(c, 1, 3), free(c, 3, 5), free(c, 5, 1), free(c, 1, 3, 5)]
    real = sum(d[1] == 'К' and d[3] == a and d[5] == b for d in seven)
    assert real == len(f[0]) * len(f[1]) * len(f[2]) * len(f[3])
    print('  К', a, b, '|', ' | '.join(','.join(x) or 'нет' for x in f), '|', len(f[0]) * len(f[1]) * len(f[2]))
print('цвет кружка 1 → раскрасок 1–7:', dict(Counter(c[1] for c in seven)))
def trap(name, *drop):
    t7 = len(cnt(range(1, 8), [e for e in E7 if e not in drop]))
    t9 = len(cnt(range(1, 10), [e for e in E if e not in drop]))
    print(f'ловушка «{name}»: 1–7 = {t7}, всего {t9}')


trap('забыт отрезок 6–1', (6, 1))
trap('7 три цвета всегда', (7, 3), (7, 5))
trap('8 три цвета (без отрезка 8–5)', (8, 5))
