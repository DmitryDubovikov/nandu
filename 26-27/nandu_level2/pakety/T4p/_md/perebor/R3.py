"""Глава 0, пример 3 «Марки»: номера расставлены змейкой по одному до 300; сверка таблицы, роста и ответа."""
pos, n, c = {}, 1, 1
while n <= 300:
    for r in ((1, 2, 3) if c % 2 else (3, 2, 1)):
        pos[n] = (r, c)
        n += 1
    c += 1
at = {v: k for k, v in pos.items()}
for c, row in enumerate([(1, 2, 3), (6, 5, 4), (7, 8, 9), (12, 11, 10)], 1):
    assert tuple(at[r, c] for r in (1, 2, 3)) == row
assert all(at[r, c + 2] - at[r, c] == 6 for r in (1, 2, 3) for c in range(1, 99))
assert divmod(94, 6) == (15, 4) and pos[4] == (3, 2) and 2 + 15 * 2 == 32
assert pos[94] == (3, 32)
print('R3 OK')
