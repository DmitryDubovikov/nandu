"""Глава 2, крепость: полный перебор всех расстановок прямо по условию."""
from itertools import permutations
from collections import Counter
P, Q, R_ = 4, 1, 5                       # данные углы: левый верхний, правый верхний, правый нижний
free = [n for n in range(1, 9) if n not in (P, Q, R_)]
assert free == [2, 3, 6, 7, 8]
good, total = [], 0
for t, r, b, l, x in permutations(free):
    total += 1
    walls = {P + t + Q, Q + r + R_, R_ + b + x, x + l + P}
    if len(walls) == 1:
        good.append((x, t, r, b, l, walls.pop()))
worlds = Counter(g[0] for g in good)
print('расстановок:', total, '| ответ:', len(good), good, '| миры:', dict(worlds))
assert total == 120 and good == [(6, 8, 7, 2, 3, 13)]
assert worlds[2] == 0 and worlds[6] == 1
# строка «46 + x»
row = [(x, 46 + x, (46 + x) % 4 == 0) for x in free]
print(row)
assert sum(range(1, 9)) == 36 and 36 + P + Q + R_ == 46
assert row == [(2, 48, True), (3, 49, False), (6, 52, True), (7, 53, False), (8, 54, False)]
# таблицы миров: средние вычитанием
mid = lambda x, S: (S - P - Q, S - Q - R_, S - R_ - x, S - x - P)
assert (46 + 2) // 4 == 12 and mid(2, 12) == (7, 6, 5, 6)
assert (46 + 6) // 4 == 13 and mid(6, 13) == (8, 7, 2, 3)
# ловушки
assert 36 % 4 == 0 and 36 // 4 == 9 and 9 - P - Q == 4      # второй флаг 4
assert 46 % 4 != 0
assert sum(ok for *_, ok in row) == 2                        # оба x без проверки
print('ловушки: S = 9, t = 4 | 46 mod 4 =', 46 % 4, '| годных x по делимости: 2')
