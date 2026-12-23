"""T4-50-1: мост на четырёх опорах. Полный перебор всех расстановок чисел 4…32 по четырём опорам прямо по условию."""
from itertools import permutations
from collections import Counter
LO, HI = 4, 32
def plates(p):
    q = (p[0] + p[1], p[1] + p[2], p[2] + p[3])
    return q, sum(q)
sols, fit, total = [], [], 0                 # fit — итог не больше 32, повторы на табличках не проверены
for p in permutations(range(LO, HI + 1), 4):
    total += 1
    q, S = plates(p)
    if any(not LO <= v <= HI for v in (*q, S)):
        continue
    fit.append(p)
    if len({*p, *q, S}) == 8:
        sols.append(p)
W = Counter(plates(p)[0][1] for p in sols)
print('всего расстановок по опорам:', total)
print('ответ:', len(sols), 'миры по x:', dict(W))
for p in sols: print('  ', p, *plates(p))
assert total == 29 * 28 * 27 * 26 and len(sols) == 8 and W == {9: 6, 10: 2}
assert set(sols) == {q for p in [(6, 4, 5, 7), (6, 4, 5, 8), (8, 4, 5, 6), (5, 4, 6, 7)] for q in (p, p[::-1])}

# таблица границы: x → пары средних чисел, наименьшие крайние, наименьший итог
def low(x):
    out = []
    for m in range(LO, x):
        n = x - m
        if m < n:
            ends = [v for v in range(LO, HI + 1) if v not in (m, n)][:2]
            out.append(((m, n), tuple(ends), sum(ends), 2 * x + sum(ends)))
    return out
assert low(8) == [] and low(9) == [((4, 5), (6, 7), 13, 31)] and low(10) == [((4, 6), (5, 7), 12, 32)]
assert low(11) == [((4, 7), (5, 6), 11, 33), ((5, 6), (4, 7), 11, 33)]
assert all(r[3] >= 33 for x in range(12, 60) for r in low(x)) and 2 * 12 + 4 + 5 == 33

# таблицы наборов: p2 < p3, повторы на табличках ещё не проверены
def rows(x):
    return [(p, *plates(p), len({*p, *plates(p)[0], plates(p)[1]}) == 8)
            for p in sorted(fit) if p[1] + p[2] == x and p[1] < p[2]]
assert rows(9) == [((6, 4, 5, 7), (10, 9, 12), 31, True), ((6, 4, 5, 8), (10, 9, 13), 32, True),
                   ((7, 4, 5, 6), (11, 9, 11), 31, False), ((8, 4, 5, 6), (12, 9, 11), 32, True)]
assert rows(10) == [((5, 4, 6, 7), (9, 10, 13), 32, True), ((7, 4, 6, 5), (11, 10, 11), 32, False)]
assert len(fit) == 2 * (len(rows(9)) + len(rows(10)))
# последние строки таблиц: p₁ от 9 (x = 9) и от 8 (x = 10) не оставляют числа для p₄
assert not [p4 for p1 in range(9, HI + 1) for p4 in range(LO, HI + 1) if p1 + p4 <= 14 and p4 not in (4, 5)]
assert not [p4 for p1 in range(8, HI + 1) for p4 in range(LO, HI + 1) if p1 + p4 <= 12 and p4 not in (4, 6)]

# ловушки
once = sorted({p[1] + p[2] for p in permutations(range(LO, HI + 1), 4) if sum(p) <= HI})
half = sum(p[1] < p[2] for p in sols)
print('ловушки: x при счёте опор по одному разу', once, '| без проверки повторов', len(fit), '| без зеркальных', half)
assert once == list(range(9, 24)) and len(fit) == 12 and half == 4
print('OK')
