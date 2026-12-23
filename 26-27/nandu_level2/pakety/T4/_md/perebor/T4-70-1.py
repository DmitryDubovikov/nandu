"""T4-70-1, треугольный стенд: полный перебор всех расстановок прямо по условию."""
from itertools import permutations
from collections import Counter
free = [n for n in range(1, 10) if n not in (2, 3, 4)]
good, total, s15 = [], 0, 0
for x, l1, l2, r, b1, b2 in permutations(free):
    total += 1
    left, right, down = 2 + l1 + l2 + x, x + r + 4 + 3, 2 + b1 + b2 + 3
    if left == right == down:
        good.append((x, l1, l2, r, b1, b2, left))
        s15 += left == 15
W = Counter(g[0] for g in good)
print('расстановок:', total, '| ответ:', len(good), '| миры:', dict(W))
for g in good:
    print('  x, l1, l2, r, b1, b2, S =', g)
assert total == 720 and len(good) == 8 and W == {1: 4, 7: 4}
# (*) и таблица по x
assert free == [1, 5, 6, 7, 8, 9] and sum(range(1, 10)) == 45
assert [50 + x for x in free] == [51, 55, 56, 57, 58, 59]
assert [x for x in free if (50 + x) % 3 == 0] == [1, 7]
assert all(3 * g[6] == 50 + g[0] for g in good)
# миры: S, r, наборы, пары для нижней стороны через напарника
exp = {1: (17, 9, (5, 7), (6, 8), 12, {5: 7, 6: 6, 7: 5, 8: 4}),
       7: (19, 5, (6, 8), (1, 9), 14, {1: 13, 6: 8, 8: 6, 9: 5})}
sets = set()
for x, (S, r, bb, ll, T, mate) in exp.items():
    w = [g for g in good if g[0] == x]
    assert {g[6] for g in w} == {S} and {g[3] for g in w} == {r}
    assert {tuple(sorted(g[4:6])) for g in w} == {bb} and {tuple(sorted(g[1:3])) for g in w} == {ll}
    assert len({g[4:6] for g in w}) == 2 and len({g[1:3] for g in w}) == 2
    assert S - 5 == T and {n: T - n for n in free if n not in (x, r)} == mate
    sets |= {(x, r, bb, ll)}
# ловушки
assert s15 == 0                                   # S = 15: способов нет
extra = [p for p in ((5, 7), (4, 8)) if sum(p) == 12]
t2 = len(extra) * 2 * 2 + W[7]
assert t2 == 12 and len(sets) == 2
print('ловушки: при S = 15 способов', s15, '| с лишней парой 4 и 8:', t2, '| только наборы:', len(sets))
