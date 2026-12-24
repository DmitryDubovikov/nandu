"""T4-O-2, три коврика уступами: полный перебор всех расстановок прямо по условию."""
from itertools import permutations
from collections import Counter
MATS = [[(i + a, i + b) for a in (0, 1) for b in (0, 1)] for i in range(3)]
CELLS = sorted({c for m in MATS for c in m})
G = {(0, 0): 4, (1, 1): 13, (3, 3): 11}
X = (2, 2)                                             # пустая общая клетка
assert len(CELLS) == 10
assert set(MATS[0]) & set(MATS[1]) == {(1, 1)} and set(MATS[1]) & set(MATS[2]) == {X}
assert not set(MATS[0]) & set(MATS[2])
empty = [c for c in CELLS if c not in G]
free = [n for n in range(4, 14) if n not in G.values()]
assert free == [5, 6, 7, 8, 9, 10, 12]
good, total = [], 0
for p in permutations(free):
    total += 1
    v = {**G, **dict(zip(empty, p))}
    s = [sum(v[c] for c in m) for m in MATS]
    assert sum(s) == 98 + v[X]                         # первая формула: 3 · S = 98 + x
    if s[0] == s[1] == s[2]:
        good.append((v[X], s[0], v))
worlds = Counter(g[0] for g in good)
print('расстановок:', total, '| ответ:', len(good), '| миры:', dict(worlds))
sets = {(x, S, *(tuple(sorted(v[c] for c in m if c in empty and c != X)) for m in MATS)) for x, S, v in good}
for t in sorted(sets):
    print('x, S, пары (верхний, средний, нижний):', t)
assert total == 5040 and len(good) == 24 and worlds == {7: 16, 10: 8}
assert sorted(sets) == [
    (7, 35, (6, 12), (5, 10), (8, 9)), (7, 35, (8, 10), (6, 9), (5, 12)), (10, 36, (7, 12), (5, 8), (6, 9))]
# строки списка
assert sum(range(4, 14)) == 85
rows = [(x, 85 + 13 + x, (85 + 13 + x) % 3 == 0) for x in free]
assert rows == [(5, 103, False), (6, 104, False), (7, 105, True), (8, 106, False), (9, 107, False), (10, 108, True), (12, 110, False)]
assert 105 == 3 * 35 and 108 == 3 * 36
assert [x for x in range(4, 14) if (98 + x) % 3 == 0] == [4, 7, 10, 13]
assert [x for x in free if (98 + x) % 3 == 0] == [7, 10]
print('строки списка:', rows)
