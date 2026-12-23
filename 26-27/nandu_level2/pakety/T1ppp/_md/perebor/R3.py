"""Глава 0, пример 3: наклейки, 10*N10 + 4*N4 + 2*N2 = 26, все неизвестные >= 1."""
R = range(0, 41)
vse = [(a, b, d) for a in R for b in R for d in R if 10*a + 4*b + 2*d == 26]
otvet = [t for t in vse if min(t) >= 1]
print(otvet)
assert otvet == [(1, 1, 6), (1, 2, 4), (1, 3, 2), (2, 1, 1)]
assert [sum(t[0] == a for t in otvet) for a in (1, 2, 3)] == [3, 1, 0]   # длины групп
assert (26 - 10*1, 26 - 10*2) == (16, 6)
assert (1, 4, 0) in vse and (1, 4, 0) not in otvet    # строка N4 = 4, N2 = 0
assert 4*2 == 8 > 6 and 10*3 == 30 > 26               # строки «не хватает»
