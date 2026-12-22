# Глава 1 учебника Т3: восемь одинаковых монет по четырём копилкам (красная, синяя, зелёная, жёлтая), пустых нет.
# Перебор «в лоб»: все четвёрки чисел от 0 до 8, отбор по условиям.
from itertools import product, permutations, combinations

N = 8
lay = [t for t in product(range(N + 1), repeat=4) if sum(t) == N]
good = [t for t in lay if min(t) >= 1]
print('N(раскладок) =', len(good))
assert len(good) == 35

# Список по порядку: красная = 1, синяя = 1, зелёная = 1, 2, …, жёлтая — остаток
first = [t for t in lay if t[0] == 1 and t[1] == 1]
first.sort(key=lambda t: t[2])
print('первая группа (красная 1, синяя 1):', [(t, 'да' if min(t) >= 1 else 'нет') for t in first if t[2] >= 1])
assert [t for t in first if t[2] >= 1] == [(1, 1, 1, 5), (1, 1, 2, 4), (1, 1, 3, 3), (1, 1, 4, 2), (1, 1, 5, 1), (1, 1, 6, 0)]
# длины следующих групп (красная 1, синяя 2, 3, 4, 5, 6)
lens = [len([t for t in good if t[0] == 1 and t[1] == b]) for b in range(1, 7)]
print('длины групп по синей при красной 1:', lens)
assert lens == [5, 4, 3, 2, 1, 0]

# Раскладка в ряд монет с перегородками: промежуток i — между монетами i и i + 1 (i = 1..7)
def gaps(t):
    s, out = 0, []
    for x in t[:-1]:
        s += x
        out.append(s)
    return tuple(out)

def from_gaps(g):
    pts = (0,) + tuple(g) + (N,)
    return tuple(pts[i + 1] - pts[i] for i in range(4))

G = {gaps(t) for t in good}
assert len(G) == len(good)                                   # разные раскладки — разные места перегородок
assert all(len(set(g)) == 3 and min(g) >= 1 and max(g) <= 7 for g in G)  # не на краю, не две в одном промежутке
assert G == set(combinations(range(1, 8), 3))                # любой выбор трёх промежутков из семи — раскладка
print('N(выборов 3 промежутков из 7) =', len(G))
assert gaps((1, 1, 3, 3)) == (1, 2, 5) and from_gaps((2, 4, 7)) == (2, 2, 3, 1)
print('примеры: (1, 1, 3, 3) -> промежутки', gaps((1, 1, 3, 3)), '; промежутки (2, 4, 7) -> раскладка', from_gaps((2, 4, 7)))

# Довод C(7, 3): по одной — 7 · 6 · 5, порядков одних и тех же трёх промежутков 3 · 2 · 1
ordered = list(permutations(range(1, 8), 3))
assert len(ordered) == 210 and len(list(permutations(range(3)))) == 6 and 210 // 6 == 35
print('по одной перегородке:', len(ordered), '; порядков трёх промежутков:', 6)

# Ловушки
print('ловушка 1 (по очереди без деления):', len(ordered)); assert len(ordered) == 210
print('ловушка 2 (пустые копилки разрешены):', len(lay)); assert len(lay) == 165
extra = list(product(range(4), repeat=4))   # четыре оставшиеся монеты, каждая — в любую из четырёх копилок
print('ловушка 3 (по монете в копилку, остальные четыре — куда угодно):', len(extra)); assert len(extra) == 256
print('OK')
