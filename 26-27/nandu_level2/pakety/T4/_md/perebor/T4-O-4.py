"""T4-O-4: два щита 2 × 2 с общей клеткой, ящики 1, 2, 3, 4, 8, 9, 12, 13 (один лишний), суммы щитов равны."""
from itertools import permutations, combinations
from collections import Counter

W = (1, 2, 3, 4, 8, 9, 12, 13)
total = 0
ok = []                                               # x, p, q, r, s, t, u
for z in permutations(W, 7):
    total += 1
    x, p, q, r, s, t, u = z
    if x + p + q + r == x + s + t + u:
        ok.append(z)
        assert p + q + r == s + t + u                 # первая формула
print('всего расстановок', total, 'ответ', len(ok))
assert total == 40320 and len(ok) == 1008

worlds = Counter(frozenset((frozenset(z[1:4]), frozenset(z[4:]))) for z in ok)
for w, n in sorted(worlds.items(), key=lambda e: sorted(map(sorted, e[0]))):
    a, b = sorted(map(sorted, w))
    print(a, b, 'сумма', sum(a), 'способов', n)
    xs = {z[0] for z in ok if frozenset((frozenset(z[1:4]), frozenset(z[4:]))) == w}
    assert xs == set(W) - set(a) - set(b) and len(xs) == 2
    assert len({z[1:] for z in ok if frozenset((frozenset(z[1:4]), frozenset(z[4:]))) == w}) == 72
assert len(worlds) == 7 and set(worlds.values()) == {144}
assert len(ok) == 7 * 72 * 2

# строки списка: сумма, наименьшая сумма остальных, другая тройка
rows = {}
for t in list(combinations(W, 3))[:6]:
    rest = [n for n in W if n not in t]
    rows[t] = (sum(t), sum(rest[:3]), [v for v in combinations(rest, 3) if sum(v) == sum(t)])
    print(t, *rows[t])
assert rows == {(1, 2, 3): (6, 21, []), (1, 2, 4): (7, 20, []), (1, 2, 8): (11, 16, []), (1, 2, 9): (12, 15, []),
                (1, 2, 12): (15, 15, [(3, 4, 8)]), (1, 2, 13): (16, 15, [(3, 4, 9)])}
