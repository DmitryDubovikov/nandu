# Глава 2: люстра, пять кружков, шесть отрезков, три цвета. Полный перебор 3^5.
from itertools import product
E = [(1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5)]
C = 'КСЗ'
allc = [dict(zip(range(1, 6), t)) for t in product(C, repeat=5)]
ok = [c for c in allc if all(c[u] != c[v] for u, v in E)]
same = [c for c in ok if c[1] == c[2]]; diff = [c for c in ok if c[1] != c[2]]
print('всего', len(allc), 'N =', len(ok), 'одного:', len(same), 'разного:', len(diff))
for a, d in product(C, repeat=2):
    rest = [x for x in C if x not in (a, d)]
    k = sum(c[1] == a and c[2] == d for c in ok)
    assert k == len(rest) ** 3
    print(a, d, '| остаются', ', '.join(rest), '| раскрасок 3, 4, 5:', k)
print('раскрасок 1, 2:', len({(c[1], c[2]) for c in same}), len({(c[1], c[2]) for c in diff}))
# ловушки
print('забыт мир «одного цвета»:', len(diff))
print('всегда один цвет:', len({(c[1], c[2]) for c in ok}) * 1 ** 3)
print('смотреть только на кружок 1:', sum(all(c[1] != c[m] for m in (3, 4, 5)) for c in allc))
