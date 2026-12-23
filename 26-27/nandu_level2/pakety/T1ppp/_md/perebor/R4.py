"""Глава 0, пример 4: три разных числа не меньше 3 с суммой 16, порядок не важен."""
R = range(3, 41)
otvet = sorted({tuple(sorted((a, b, d))) for a in R for b in R for d in R
                if a + b + d == 16 and len({a, b, d}) == 3})
print(otvet)
assert otvet == [(3, 4, 9), (3, 5, 8), (3, 6, 7), (4, 5, 7)]
assert [sum(t[0] == a for t in otvet) for a in (3, 4, 5)] == [3, 1, 0]   # длины групп
tab = [(3, 4, 9, 1), (3, 5, 8, 1), (3, 6, 7, 1), (3, 7, 6, 0), (4, 5, 7, 1), (4, 6, 6, 0), (5, 6, 5, 0)]
for a, b, d, g in tab:
    assert a + b + d == 16 and bool(g) == (a < b < d) == ((a, b, d) in otvet)
assert 5 + 6 + 7 == 18 > 16
