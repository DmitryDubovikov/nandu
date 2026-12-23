"""Глава 0, пример 5: пять стульев по кругу, ход через один стул; все порядки пяти стульев."""
from itertools import permutations
M = {a: sorted(((a - 1 + d) % 5) + 1 for d in (2, -2)) for a in range(1, 6)}
print('ходы', M); assert M == {1: [3, 4], 2: [4, 5], 3: [1, 5], 4: [1, 2], 5: [2, 3]}
ok = [''.join(map(str, p)) for p in permutations(range(1, 6)) if all(p[i + 1] in M[p[i]] for i in range(4))]
L = {1: '13524 14253', 2: '24135 25314', 3: '31425 35241', 4: '41352 42531', 5: '52413 53142'}
for a in L:
    g = [p for p in ok if p[0] == str(a)]; print('начало', a, g, len(g)); assert g == L[a].split()
ob = [p for p in ok if p < p[::-1]]
print('строк', len(ok), 'обходов', len(ob), ob)
assert len(ok) == 10 and ob == '13524 14253 24135 25314 31425'.split()
