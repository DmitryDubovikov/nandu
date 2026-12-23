"""Глава 0, пример 1: скамейки, 6*N6 + 2*N2 = 36, обе неизвестные >= 1."""
R = range(-100, 101)
vse = [(a, b) for a in R for b in R if 6*a + 2*b == 36]
otvet = [(a, b) for a, b in vse if a >= 1 and b >= 1]
print(otvet)
assert otvet == [(1, 15), (2, 12), (3, 9), (4, 6), (5, 3)]
# таблица: N6, мест на остальных, N2, годится
tab = [(1, 30, 15, 1), (2, 24, 12, 1), (3, 18, 9, 1), (4, 12, 6, 1), (5, 6, 3, 1), (6, 0, 0, 0)]
for a, m, b, g in tab:
    assert (a, b) in vse and m == 36 - 6*a and bool(g) == ((a, b) in otvet)
assert all(36 - 6*a < 0 for a in range(7, 101))      # дальше мест не хватает
assert max(a for a in R if 6*a <= 36 - 2*1) == 5     # граница
