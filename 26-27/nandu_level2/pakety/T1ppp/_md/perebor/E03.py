"""Глава 3 учебника Т1‴: четыре мешочка, 21 орех, в каждом от 2 до 8, числа разные.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/E03.py
"""
from itertools import product

S = 21
# все неубывающие четвёрки с суммой 21, числа от 0 до 21 — шире любых границ решения
ALL = [t for t in product(range(S + 1), repeat=4) if sum(t) == S and t[0] <= t[1] <= t[2] <= t[3]]


def find(lo=2, hi=8, distinct=True):
    return [t for t in ALL if t[0] >= lo and t[3] <= hi and (not distinct or len(set(t)) == 4)]


ans = find()
print('возможности:', ans)
assert ans == [(2, 4, 7, 8), (2, 5, 6, 8), (3, 4, 6, 8), (3, 5, 6, 7)]

# таблица x1: наименьшая сумма четырёх растущих чисел
for x, m, ok in [(2, 14, True), (3, 18, True), (4, 22, False)]:
    assert sum(range(x, x + 4)) == m and (m <= S) == ok

# миры: строки таблиц x2 и таблиц границ x3
WORLDS = {
    2: (19, [(3, 12, True), (4, 15, True), (5, 18, True), (6, 21, False)],
        [(3, 16, 8, 4, 7, []), (4, 15, 7, 5, 7, [(7, 8)]), (5, 14, 6, 6, 6, [(6, 8)])]),
    3: (18, [(4, 15, True), (5, 18, True), (6, 21, False)],
        [(4, 14, 6, 5, 6, [(6, 8)]), (5, 13, 5, 6, 6, [(6, 7)])]),
}
for x1, (rest, mins, rows) in WORLDS.items():
    assert rest == S - x1
    assert mins[0][0] == x1 + 1
    for x2, m, ok in mins:
        assert 3 * x2 + 3 == m and (m <= rest) == ok
    assert [r[0] for r in rows] == [m[0] for m in mins if m[2]]
    for x2, s, low8, low2, high, pairs in rows:
        assert s == rest - x2 and low8 == s - 8 and low2 == x2 + 1
        assert high == max(v for v in range(s) if v < s - v)
        assert pairs == [(v, s - v) for v in range(max(low8, low2), high + 1)]
        assert pairs == [t[2:] for t in ans if t[:2] == (x1, x2)]

no_max, no_diff, no_min = find(hi=S), find(distinct=False), find(lo=1)
print('без «не больше 8»:', len(no_max), '| без «разные»:', len(no_diff), '| без «не меньше 2»:', len(no_min))
assert len(no_max) == 11 and (2, 3, 4, 12) in no_max
assert (5, 5, 5, 6) in no_diff
assert set(no_min) - set(ans) == {(1, 5, 7, 8)}
