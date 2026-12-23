"""Задача T1ppp-30-1: 19 уровней по 2, 4 и 7 очков, вместе 83 очка, каждого вида хотя бы один.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/T1ppp-30-1.py
"""
from itertools import product

N, S = 19, 83
# все тройки (лёгких, средних, сложных) от 0 до 83 / очки; условия проверяются прямо
BOX = product(range(S // 2 + 1), range(S // 4 + 1), range(S // 7 + 1))
ZERO = sorted((t for t in BOX if sum(t) == N and 2 * t[0] + 4 * t[1] + 7 * t[2] == S), key=lambda t: t[2])
ans = [t for t in ZERO if min(t) >= 1]
print('возможности (лёгких, средних, сложных):', ans)
assert ans == [(1, 15, 3), (4, 10, 5), (7, 5, 7)]

# уравнение (*) равносильно сумме 83 при 19 уровнях
for n4, n7 in product(range(N + 1), repeat=2):
    assert (2 * (N - n4 - n7) + 4 * n4 + 7 * n7 == S) == (2 * n4 + 5 * n7 == 45)

# границы N₇
assert max(v for v in range(S) if 5 * v <= 43) == 8
assert min(v for v in range(S) if 3 * v >= 45 - 2 * 18) == 3

# таблица N₇ от 3 до 8
table = {3: (30, 15), 4: (25, None), 5: (20, 10), 6: (15, None), 7: (10, 5), 8: (5, None)}
assert list(table) == list(range(3, 9))
for n7, (twice, n4) in table.items():
    assert twice == 45 - 5 * n7 and n4 == (twice // 2 if twice % 2 == 0 else None)
assert [v for v in table if table[v][1]] == [t[2] for t in ans]

# суммы в таблице ответа
for t, parts in zip(ans, [(2, 60, 21), (8, 40, 35), (14, 20, 49)]):
    assert parts == (2 * t[0], 4 * t[1], 7 * t[2]) and sum(parts) == S

# ловушка 1: после вычитания оставлены полные очки
full = [(N - m - h, m, h) for m, h in product(range(1, N), repeat=2) if 4 * m + 7 * h == 45 and N - m - h >= 1]
print('полные очки после вычитания:', full)
assert full == [(10, 6, 3)] and 2 * 10 + 4 * 6 + 7 * 3 == 20 + 24 + 21 == 65
# ловушка 2: число уровней не проверено
free = [(m, h) for h, m in product(range(1, S), repeat=2) if 2 * m + 5 * h == 45]
print('число уровней забыто (средних, сложных):', free)
assert free == [(20, 1), (15, 3), (10, 5), (5, 7)]
# ловушка 3: забыто «хотя бы один»
print('без «хотя бы один»:', ZERO)
assert set(ZERO) - set(ans) == {(10, 0, 9)}
print('OK')
