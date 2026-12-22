"""Глава 1: аквариум — гуппи 1/3, неоны 2/5, сомиков 16; 30 % гуппи красные, остальные синие."""
from fractions import Fraction as F
sol = []
for n in range(1, 100001):
    g, t = n * F(1, 3), n * F(2, 5)
    if n - g - t != 16: continue
    red = g * F(30, 100); blue = g - red
    assert all(v.denominator == 1 for v in (g, t, red, blue)), 'нецелое'
    sol.append(tuple(map(int, (n, g, t, red, blue))))
assert sol == [(60, 20, 24, 6, 14)], sol
assert 1 - F(1, 3) - F(2, 5) == F(4, 15) and F(16) / F(4, 15) == 60 and 20 * F(70, 100) == 14
print('ok', 'всего 60, гуппи 20, неоны 24, сомики 16, красные 6, синие 14')
