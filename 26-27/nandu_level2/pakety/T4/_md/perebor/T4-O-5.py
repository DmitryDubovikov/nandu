"""T4-O-5, причалы вокруг озера: полный перебор всех расстановок прямо по условию."""
from itertools import permutations
from collections import Counter
# причалы по кругу 0..5; красный 0, синий 3 (напротив); соседи — по дорожке
RED, BLUE = 0, 3
good, total = Counter(), 0
for v in permutations(range(1, 11), 6):
    total += 1
    if v[RED] * v[BLUE] != 24:
        continue
    if all(v[(RED + d) % 6] < v[RED] for d in (1, -1)) and all(v[(BLUE + d) % 6] > v[BLUE] for d in (1, -1)):
        good[v[RED], v[BLUE]] += 1
N = sum(good.values())
print('расстановок:', total, '| ответ:', N, '| миры (красный, синий):', dict(sorted(good.items())))
# строки списка
rows = [(r, 24 // r if 24 % r == 0 else None) for r in range(1, 11)]
assert rows == [(1, 24), (2, 12), (3, 8), (4, 6), (5, None), (6, 4), (7, None), (8, 3), (9, None), (10, None)]
pairs = [(r, b) for r, b in rows if b and b <= 10 and b != r]
assert pairs == [(3, 8), (4, 6), (6, 4), (8, 3)]
# первая формула: все четыре мира непустые и в сумме дают ответ
assert sorted(good) == pairs and N == sum(good[p] for p in pairs)
assert total == 151200
# независимый счёт мира: места соседей красного, потом соседей синего
def world(r, b):
    free = [n for n in range(1, 11) if n not in (r, b)]
    return sum(1 for p in permutations(free, 4) if max(p[:2]) < r and min(p[2:]) > b)
assert all(world(*p) == good[p] for p in pairs)
assert dict(good) == {(3, 8): 4, (4, 6): 72, (6, 4): 192, (8, 3): 524} and N == 792
print('все проверки сошлись')
