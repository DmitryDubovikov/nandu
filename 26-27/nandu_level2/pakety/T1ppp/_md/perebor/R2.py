"""Глава 0, пример 2: кольца на колышках, 7*N7 + 3*N3 = 52, обе неизвестные >= 1."""
R = range(1, 101)
otvet = [(a, b) for a in R for b in R if 7*a + 3*b == 52]
print(otvet)
assert otvet == [(1, 15), (4, 8), (7, 1)]
# таблица: N7, очки за дальний, очки за ближний, N3 (None — не делится)
tab = [(1, 7, 45, 15), (2, 14, 38, None), (3, 21, 31, None), (4, 28, 24, 8),
       (5, 35, 17, None), (6, 42, 10, None), (7, 49, 3, 1)]
for a, z, s, b in tab:
    assert z == 7*a and s == 52 - z
    assert b == (s // 3 if s % 3 == 0 else None)
assert 7*8 == 56 and all(7*a > 52 for a in range(8, 101))
assert (7, 28, 49, 52) == (3*2 + 1, 3*9 + 1, 3*16 + 1, 3*17 + 1)
assert [a for a in range(1, 8) if 7*a % 3 == 52 % 3] == [1, 4, 7]
