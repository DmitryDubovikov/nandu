# Лесенка: 1–5 без повторов, сумма трёх нижних = сумме трёх верхних
from itertools import permutations
allp = list(permutations(range(1, 6)))
g = [p for p in allp if sum(p[:3]) == sum(p[2:])]
by = {x: [p for p in g if p[2] == x] for x in range(1, 6)}
print('всего', len(allp), 'годных', len(g), {x: len(v) for x, v in by.items()})
assert [x for x in by if by[x]] == [1, 3, 5]
for x, tot in zip(range(1, 6), (16, 17, 18, 19, 20)):
    assert 15 + x == tot
    assert all(sum(p[:3]) + sum(p[2:]) == tot for p in allp if p[2] == x)
    assert bool(by[x]) == (tot % 2 == 0)
for x, S in ((1, 8), (3, 9), (5, 10)):
    assert {sum(p[:3]) for p in by[x]} == {S}
for p in [(2, 5, 1, 3, 4), (1, 5, 3, 2, 4), (1, 4, 5, 2, 3)]:
    assert p in g
print('OK')
