"""Глава 4, деревья в парке: перебор числа всех деревьев, все части целые."""
from fractions import Fraction as F
sol = []
for n in range(1, 20001):
    h = n * F(5, 8); s = h * F(3, 4); m = s * F(2, 5)
    if m == 12: sol.append((n, h, s, m))
assert len(sol) == 1
n, h, s, m = sol[0]
parts = [h, n - h, s, h - s, m, s - m]
assert all(F(p).denominator == 1 and p > 0 for p in parts)
assert (s, h, n - h) == (30, 40, 24)
print('ok', 'сосен', s, 'хвойных', h, 'лиственных', n - h, 'всех', n)
