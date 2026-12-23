"""Глава 4 учебника Т1‴: 20 билетов в музей по 3, 4 и 6 песо, вместе 90 песо, каждого вида хотя бы один.

python3 26-27/nandu_level2/pakety/T1ppp/_md/perebor/E04.py
"""
from itertools import product

N, S = 20, 90
# все тройки (детских, школьных, взрослых), на которые хватает 90 песо; число билетов ещё не учтено
BOX = list(product(range(S // 3 + 1), range(S // 4 + 1), range(S // 6 + 1)))
MONEY = [t for t in BOX if 3 * t[0] + 4 * t[1] + 6 * t[2] == S]
ZERO = sorted((t for t in MONEY if sum(t) == N), key=lambda t: t[2])
ans = [t for t in ZERO if min(t) >= 1]
print('возможности (детских, школьных, взрослых):', ans)
assert ans == [(2, 12, 6), (4, 9, 7), (6, 6, 8), (8, 3, 9)]

# уравнение (*) равносильно сумме 90 при 20 билетах
for n4, n6 in product(range(N + 1), repeat=2):
    n3 = N - n4 - n6
    assert (3 * n3 + 4 * n4 + 6 * n6 == S) == (n4 + 3 * n6 == 30)

# границы N₆: сверху из N₄ ≥ 1, снизу из N₄ + N₆ ≤ 19
top = [n6 for n6 in range(1, S) if 30 - 3 * n6 >= 1]
assert top == list(range(1, 10)) and max(v for v in range(S) if 3 * v <= 29) == 9
assert min(v for v in range(S) if 2 * v >= 30 - 19) == 6
assert [n6 for n6 in top if (30 - 3 * n6) + n6 <= 19] == [6, 7, 8, 9]

# таблица возможностей и проверка суммы в таблице ответа
for (n6, n4, n3), parts in zip([(6, 12, 2), (7, 9, 4), (8, 6, 6), (9, 3, 8)],
                               [(6, 48, 36), (12, 36, 42), (18, 24, 48), (24, 12, 54)]):
    assert n4 == 30 - 3 * n6 and n3 == N - n4 - n6 and (n3, n4, n6) in ans
    assert parts == (3 * n3, 4 * n4, 6 * n6) and sum(parts) == S

# ловушка 1: после вычитания оставлены полные цены
full = [(N - b - g, b, g) for b, g in product(range(1, N), repeat=2) if 4 * b + 6 * g == 30 and N - b - g >= 1]
print('полные цены после вычитания:', full)
assert sorted(full) == [(13, 6, 1), (14, 3, 3)] and not set(full) & set(ans)
# ловушка 2: число билетов не проверено
assert len(top) == 9 and 30 - 3 * 4 == 18 and 18 + 4 > N
# ловушка 3: забыто «хотя бы один»
print('без «хотя бы один»:', ZERO)
assert set(ZERO) - set(ans) == {(0, 15, 5), (10, 0, 10)}
# «других нет»: при N₆ ≤ 5 детских не остаётся, при N₆ ≥ 10 не остаётся школьных
assert all(N - (30 - 3 * v) - v <= 0 for v in range(6)) and all(30 - 3 * v <= 0 for v in range(10, 21))
print('OK')
