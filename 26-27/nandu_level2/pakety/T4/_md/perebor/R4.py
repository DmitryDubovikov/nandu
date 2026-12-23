# Окно: 1–6 без повторов, верх: произведение 6, низ: сумма 7
from itertools import permutations
allp = list(permutations(range(1, 7), 4))  # tl, tr, bl, br
g = [p for p in allp if p[0] * p[1] == 6 and p[2] + p[3] == 7]
A, B = [(1, 6), (6, 1)], [(2, 5), (3, 4), (4, 3), (5, 2)]
exp = {1: (6, B), 2: (3, A), 3: (2, A), 4: (None, []), 5: (None, []), 6: (1, B)}
for tl, (tr, low) in exp.items():
    w = [p for p in g if p[0] == tl]
    assert [p[2:] for p in w] == low and all(p[1] == tr for p in w)
print('всего', len(allp), 'годных', len(g), {k: len(v[1]) for k, v in exp.items()})
assert len(g) == 4 + 2 + 2 + 4 == 12
print('OK')
