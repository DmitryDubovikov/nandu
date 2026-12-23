# Бабочка: 1–12, все три разные, тело = левое · правое
from itertools import permutations
allp = list(permutations(range(1, 13), 3))  # левое, тело, правое
g = [p for p in allp if p[1] == p[0] * p[2]]
rows = [(2, 6, 3), (2, 8, 4), (2, 10, 5), (2, 12, 6), (3, 12, 4)]
assert sorted(p for p in g if p[0] < p[2]) == sorted(rows)
assert sorted(g) == sorted(rows + [p[::-1] for p in rows])
assert not [p for p in g if min(p[0], p[2]) in (1, 4, 5)] and 4 * 5 == 20 > 12
print('всего', len(allp), 'годных', len(g), 'пар', len(rows))
assert len(g) == 5 * 2 == 10
print('OK')
