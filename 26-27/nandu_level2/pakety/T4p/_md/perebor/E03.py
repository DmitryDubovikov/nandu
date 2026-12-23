"""Глава 3 учебника Т4′: таблица камеры хранения строится целиком, число за числом, без периода и формул."""
T, num, x = {}, 0, 0            # T[строка, столбец] = число
while x < 400:
    x += 1
    for r in ([1, 2, 3, 4] if x % 2 == 1 else [3, 2]):
        num += 5
        T[r, x] = num
where = {v: p for p, v in T.items()}
col = lambda x: [T[r, x] for r in range(1, 5) if (r, x) in T]
# ответы
assert where[500] == (4, 33)
assert where[1230] == (2, 82)
assert col(21) == [305, 310, 315, 320]
# список столбцов рисунка и край рисунка
for x in range(1, 7):
    rows = [r for r in range(1, 5) if (r, x) in T]
    c = col(x)
    assert (rows, c == sorted(c)) == (([1, 2, 3, 4], True) if x % 2 else ([2, 3], False))
assert max(col(6)) == 90
# таблица рамки
assert [[T[r, x] for x in (1, 3, 5)] for r in range(1, 5)] == [[5, 35, 65], [10, 40, 70], [15, 45, 75], [20, 50, 80]]
# (*) на всей построенной таблице; меньший период не годится
assert all(T.get((r, x + 2)) == T[r, x] + 30 for r, x in T if x + 2 <= 400)
assert all(((r, x) in T) == ((r, x + 2) in T) for r in range(1, 5) for x in range(1, 399))
assert any(((r, 1) in T) != ((r, 2) in T) for r in range(1, 5))
assert all(len(col(x)) + len(col(x + 1)) == 6 for x in range(1, 400))
# деления и опорные места
assert divmod(500, 30) == (16, 20) and where[20] == (4, 1) and 1 + 16 * 2 == 33
assert divmod(1230, 30) == (41, 0) and 0 not in where and where[30] == (2, 2) and 2 + 40 * 2 == 82
assert 30 + 40 * 30 == 1230 and 20 + 16 * 30 == 500
assert sorted(col(1) + col(2)) == [5, 10, 15, 20, 25, 30] and col(1) == [5, 10, 15, 20]
assert divmod(21, 2) == (10, 1) and [v + 300 for v in col(1)] == col(21)
# ловушки
assert 5 + 10 * 6 == 65 and 2 + 41 * 2 == 84
assert divmod(500, 8 * 5) == (12, 20) and 1 + 12 * 2 == 25
print('OK')
