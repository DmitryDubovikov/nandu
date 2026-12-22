# Две рейки из 1, 2, ..., 20 дм (по одной каждой длины): общая длина
from itertools import combinations
р = range(1, 21)
пары = list(combinations(р, 2))
группы = {m: [m + b for b in р if b > m] for m in р}
for m in (1, 2, 3):
    print("короткая", m, "| общая длина:", группы[m])
assert группы[1] == list(range(3, 22))
assert группы[2] == list(range(5, 23))
assert группы[3] == list(range(7, 24))
# закон списка: в группе подряд, последняя длина группы на 1 больше предыдущей
for m in range(1, 20):
    assert группы[m] == list(range(2 * m + 1, m + 21))
assert группы[20] == []
суммы = sorted({x + y for x, y in пары})
print("пар:", len(пары), "| длины:", суммы[0], "...", суммы[-1], "| всего:", len(суммы))
assert суммы == list(range(3, 40))
# таблица примеров: 1 + (2..20), потом (2..19) + 20
примеры = [(1, b) for b in range(2, 21)] + [(m, 20) for m in range(2, 20)]
assert all(п in пары for п in примеры)
assert [x + y for x, y in примеры] == суммы
print("пример есть для каждой длины:", [x + y for x, y in примеры] == суммы)
