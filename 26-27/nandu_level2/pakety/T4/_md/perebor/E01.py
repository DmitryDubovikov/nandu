"""Глава 1: стеллаж «H», банки 1–7. Полный перебор всех расстановок прямо по условию."""
from itertools import permutations
from collections import Counter

ALL = [p for p in permutations(range(1, 8)) if p[0] == 1]          # банка 1 вверху левой стойки
def labels(p):
    l1, l2, l3, r1, r2, r3, x = p
    return l1 + l2 + l3, r1 + r2 + r3, l2 + x + r2

sol = [p for p in ALL if labels(p)[0] == 12 and sum(labels(p)) == 40]
worlds = Counter((p[1], p[4]) for p in sol)
print('расстановок всего', len(ALL), '| с ярлыком 12 слева', sum(labels(p)[0] == 12 for p in ALL))
print('ответ', len(sol), 'миры (l2, r2):', dict(worlds))
for p in sorted(sol, key=lambda p: (p[1], p[6], p[3])):
    print('  l =', p[:3], 'r =', p[3:6], 'x =', p[6], 'ярлыки', labels(p))
assert len(ALL) == 720 and len(sol) == 12
assert worlds == {(5, 7): 6, (7, 5): 6}
assert all(p[1] + p[4] == 12 for p in sol)
assert [(l, 12 - l) for l in range(1, 8) if 1 <= 12 - l <= 7 and 12 - l != l] == [(5, 7), (7, 5)]
rows = lambda l2, x: sorted((p[3], p[5]) for p in sol if p[1] == l2 and p[6] == x)
assert rows(5, 2) == [(3, 4), (4, 3)] and rows(5, 3) == [(2, 4), (4, 2)] and rows(5, 4) == [(2, 3), (3, 2)]
assert rows(7, 2) == [(3, 6), (6, 3)] and rows(7, 3) == [(2, 6), (6, 2)] and rows(7, 6) == [(2, 3), (3, 2)]
assert {p[2] for p in sol if p[1] == 5} == {6} and {p[2] for p in sol if p[1] == 7} == {4}
# ловушки
t1 = sum(sum(p) == 40 for p in ALL)                                 # каждый номер по одному разу
t2 = worlds[(5, 7)]
t3 = sum(sum(labels(p)) == 40 for p in ALL)                         # без ярлыка 12
print('ловушки:', t1, t2, t3)
assert (t1, t2, t3) == (0, 6, 48)
print('OK')
