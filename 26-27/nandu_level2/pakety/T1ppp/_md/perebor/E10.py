"""Глава 10: гири 2, 3, 6, 8, 10, 12, 14 кг, набрать ровно 40 кг наименьшим числом гирь."""
from itertools import combinations

G = (2, 3, 6, 8, 10, 12, 14)
T = 40

# полный перебор всех 2^7 наборов
nabory = [s for n in range(len(G) + 1) for s in combinations(G, n) if sum(s) == T]
for s in nabory:
    print(len(s), s)
n_min = min(map(len, nabory))
assert n_min == 4
assert [s for s in nabory if len(s) == 4] == [(6, 8, 12, 14)]

# таблица оценки: наибольший вес x гирь
for x, ves in {1: 14, 2: 26, 3: 36, 4: 44}.items():
    assert max(sum(s) for s in combinations(G, x)) == ves == sum(sorted(G)[-x:])
assert 36 < T <= 44

# таблица замен: гиря -> гиря легче на 4
verh = (14, 12, 10, 8)
zameny = []
for g in verh:
    h = g - (sum(verh) - T)
    itog = "нет в наборе" if h not in G else "уже на чаше" if h in verh else "да"
    zameny.append((g, h, itog))
assert zameny == [(14, 10, "уже на чаше"), (12, 8, "уже на чаше"),
                  (10, 6, "да"), (8, 4, "нет в наборе")]

# ловушка 1: жадный набор
vzyato, ves = [], 0
for g in sorted(G, reverse=True):
    if ves + g <= T:
        vzyato.append(g)
        ves += g
assert vzyato == [14, 12, 10, 3] and ves == 39
# к трём самым тяжёлым не хватает 4, такой гири нет
assert T - 36 == 4 and 4 not in G
# ловушка 2: набор из пяти гирь
assert (2, 6, 8, 10, 14) in nabory
print("OK: наименьшее", n_min)
