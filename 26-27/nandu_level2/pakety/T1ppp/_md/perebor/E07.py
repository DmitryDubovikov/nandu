"""Глава 7, мешки с кормом: 2·N2 + 5·N5 + 9·N9 = 50, все N ≥ 1, N5 кратно 3."""
R = range(0, 61)
eq = [(a, b, d) for a in R for b in R for d in R if 2 * a + 5 * b + 9 * d == 50]
sol = [t for t in eq if min(t) >= 1 and t[1] % 3 == 0]
print("решения (N2, N5, N9):", sol)
assert set(sol) == {(13, 3, 1), (4, 3, 3), (1, 6, 2)} and len(sol) == 3

# граница N5
assert 50 - 2 * 1 - 9 * 1 == 39
assert max(n for n in R if 5 * n <= 39) == 7
assert max(b for a, b, d in eq if a >= 1 and d >= 1) <= 7
assert [n for n in range(1, 8) if n % 3 == 0] == [3, 6]


# миры: граница N9 и каждая строка таблиц
def mir(n5, ostatok, gran, tabl):
    assert 50 - 5 * n5 == ostatok
    assert max(n for n in R if 9 * n <= ostatok - 2) == gran
    rows = []
    for n9 in range(1, gran + 1):
        v = ostatok - 9 * n9
        rows.append((n9, v, v // 2 if v % 2 == 0 else None))
    print("N5 =", n5, rows)
    assert rows == tabl
    assert {(r[2], n5, r[0]) for r in rows if r[2]} == {t for t in sol if t[1] == n5}


mir(3, 35, 3, [(1, 26, 13), (2, 17, None), (3, 8, 4)])
mir(6, 20, 2, [(1, 11, None), (2, 2, 1)])

# ловушка 1: вычли числа мешков, а не вес
assert (50 - 1 - 1) // 5 == 9 and 50 - 5 * 9 == 5
assert not [t for t in eq if t[1] == 9 and min(t) >= 1]
# ловушка 2: N5 = 0 посчитали подходящим
extra = [t for t in eq if t[0] >= 1 and t[2] >= 1 and t[1] % 3 == 0 and t not in sol]
print("лишние при N5 = 0:", extra)
assert set(extra) == {(16, 0, 2), (7, 0, 4)}
print("OK")
