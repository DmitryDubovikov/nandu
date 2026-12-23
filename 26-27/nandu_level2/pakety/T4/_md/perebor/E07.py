"""Глава 7, клумбы: полный перебор всех расстановок прямо по условию."""
from itertools import permutations, combinations
from collections import Counter
free = [n for n in range(1, 9) if n not in (4, 5)]
assert free == [1, 2, 3, 6, 7, 8]
total, good = 0, []
for l1, l2, m1, m2, r1, r2 in permutations(free):
    total += 1
    if l1 + l2 + 4 == 13 and 4 + m1 + m2 + 5 == 17 and 5 + r1 + r2 == 15:
        good.append((l1, l2, m1, m2, r1, r2))
key = lambda g: tuple(tuple(sorted(g[i:i + 2])) for i in (0, 2, 4))
sets = Counter(map(key, good))
print('расстановок:', total, '| ответ:', len(good), '| наборы (слева, середина, справа):', dict(sets))
assert total == 720 and len(good) == 16
assert sets == {((1, 8), (2, 6), (3, 7)): 8, ((3, 6), (1, 7), (2, 8)): 8}
# таблица наборов
left = [p for p in combinations(free, 2) if sum(p) == 9]
assert left == [(1, 8), (2, 7), (3, 6)]
rows = []
for p in left:
    rest = [n for n in free if n not in p]
    mid = [q for q in combinations(rest, 2) if sum(q) == 8]
    right = [q for q in combinations(rest, 2) if sum(q) == 10]
    rows.append((p, rest, mid, right))
    if mid:  # после пары в середине справа остаётся ровно пара с суммой 10
        assert [tuple(n for n in rest if n not in q) for q in mid] == right
print(*rows, sep='\n')
assert rows == [((1, 8), [2, 3, 6, 7], [(2, 6)], [(3, 7)]),
                ((2, 7), [1, 3, 6, 8], [], []),
                ((3, 6), [1, 2, 7, 8], [(1, 7)], [(2, 8)])]
# напарники из мелких строк под таблицей: число, напарник (сумма − число)
assert [8 - n for n in (2, 3, 7)] == [6, 5, 1]
assert [8 - n for n in (1, 3, 6, 8)] == [7, 5, 2, 0] and [10 - n for n in (1, 3, 6, 8)] == [9, 7, 4, 2]
assert [8 - n for n in (1, 2, 8)] == [7, 6, 0]
# обмен на пустых местах одной клумбы всегда верен
G = set(good)
for a, b, m, n, r, s in good:
    assert {(b, a, m, n, r, s), (a, b, n, m, r, s), (a, b, m, n, s, r)} <= G
# ловушки
t1 = len(sets)
t2 = len({(l1, l2, tuple(sorted((m1, m2))), r1, r2) for l1, l2, m1, m2, r1, r2 in good})
t3 = len(left) * 2 * 2 * 2
print('ловушки:', t1, t2, t3)
assert (t1, t2, t3) == (2, 8, 24)
