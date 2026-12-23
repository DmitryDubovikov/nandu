# E04: пять круглых клумб, 5 в центре касается 1–4, по кругу касаются 1-2, 2-3, 3-4, 4-1; пять цветов.
from itertools import product
from collections import Counter
C = 'КСЗЖФ'
RING = [(1, 2), (2, 3), (3, 4), (4, 1)]
EDGES = RING + [(5, i) for i in (1, 2, 3, 4)]
ok = lambda p, E: all(p[u - 1] != p[v - 1] for u, v in E)
ALL = list(product(C, repeat=5))
good = [p for p in ALL if ok(p, EDGES)]
print('всего', len(ALL), 'ОТВЕТ N =', len(good))
for c in C:
    g = [p for p in good if p[4] == c]
    left = [x for x in C if x != c]
    assert {x for p in g for x in p[:4]} == set(left)
    same, diff = [p for p in g if p[0] == p[2]], [p for p in g if p[0] != p[2]]
    print('кружок 5 =', c, '| остаются', ', '.join(left), '| круг', len(g), '| 1 и 3 одного цвета', len(same), '| разного', len(diff))
    for name, w in (('одного', same), ('разного', diff)):
        by13 = Counter((p[0], p[2]) for p in w)
        print('   ', name, ': N(раскрасок 1, 3) =', len(by13), ' N(раскрасок 2, 4) при каждой =', set(by13.values()),
              ' цветов у 2:', {len({p[1] for p in w if (p[0], p[2]) == k}) for k in by13},
              ' у 4:', {len({p[3] for p in w if (p[0], p[2]) == k}) for k in by13})
print('ловушка «все пять цветов»:', sum(len(set(p)) == 5 for p in good))
print('ловушка «забыть касание 4 и 1»:', sum(ok(p, [e for e in EDGES if e != (4, 1)]) for p in ALL))
print('ловушка «только цвет кружка 5»:', sum(ok(p, [e for e in EDGES if 5 in e]) for p in ALL))
