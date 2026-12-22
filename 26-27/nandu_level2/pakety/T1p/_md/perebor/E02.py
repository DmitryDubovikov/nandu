"""Глава 2: маршрут M км; 36 км = 45 % M; второй день 3/10 M."""
from fractions import Fraction as F
ok = [M for M in range(1, 20001) if M * F(45, 100) == 36]
assert ok == [80]
M = ok[0]
day2 = M * F(3, 10)
assert day2.denominator == 1 and day2 == 24
assert F(36) * F(100, 45) == M and 36 + day2 < M and M - 36 == 44
print('ok', 'маршрут', M, 'км, второй день', day2, 'км')
