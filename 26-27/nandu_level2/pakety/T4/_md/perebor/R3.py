# Брелок: числа 1–3 с повторами, x + l = x + t + b
from itertools import product
allp = list(product((1, 2, 3), repeat=4))  # x, l, t, b
g = [p for p in allp if p[0] + p[1] == p[0] + p[2] + p[3]]
S = {1: [3, 4, 4], 2: [4, 5, 5], 3: [5, 6, 6]}
for x in (1, 2, 3):
    w = [p for p in g if p[0] == x]
    assert [p[1:] for p in w] == [(2, 1, 1), (3, 1, 2), (3, 2, 1)]
    assert [p[0] + p[1] for p in w] == S[x]
print('всего', len(allp), 'годных', len(g))
assert len(g) == 3 * 3 == 9
print('OK')
