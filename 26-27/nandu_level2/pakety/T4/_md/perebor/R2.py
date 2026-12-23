# Змей: 1–7 без повторов, r = b + l, t = l + r
from itertools import permutations
allp = list(permutations(range(1, 8), 4))  # l, b, r, t
g = [p for p in allp if p[2] == p[1] + p[0] and p[3] == p[0] + p[2]]
exp = {1: [(2, 3, 4), (3, 4, 5), (4, 5, 6), (5, 6, 7)], 2: [(1, 3, 5), (3, 5, 7)], 3: [(1, 4, 7)], 4: [], 5: [], 6: [], 7: []}
for l in range(1, 8):
    assert [p[1:] for p in g if p[0] == l] == exp[l]
assert all(p[3] == p[1] + 2 * p[0] for p in g) and 1 + 2 * 4 == 9 > 7
print('всего', len(allp), 'годных', len(g), {l: len(v) for l, v in exp.items()})
assert len(g) == 4 + 2 + 1 == 7
print('OK')
