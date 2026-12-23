"""Глава 0, пример 5: прямоугольник из 30 квадратных долек, поворот не считается новым."""
R = range(1, 101)
otvet = sorted({tuple(sorted((a, b))) for a in R for b in R if a*b == 30})
print(otvet)
assert otvet == [(1, 30), (2, 15), (3, 10), (5, 6)]
tab = [(1, 30, 1), (2, 15, 1), (3, 10, 1), (4, None, 0), (5, 6, 1), (6, 5, 0)]
for a, b, g in tab:
    assert b == (30 // a if 30 % a == 0 else None)
    assert bool(g) == ((a, b) in otvet)
assert all(30 / a < a for a in range(6, 101))         # дальше только повёрнутые
