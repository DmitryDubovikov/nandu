"""Рисунки задачи T4p-50-1 «Пассажиры поезда»: 10 вагонов, в любых четырёх подряд 50 пассажиров, всего 125."""
from ris import *

N, M, SUM, TOTAL = 10, 4, 50, 125
GIVEN = {6: 9, 7: 13}
w = 9
W = N * w
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
v = lambda n: 'v' + str(n).translate(SUB)
place = lambda n: (n - 1) % M + 1

# поезд по закону условия: данные числа — в первую четвёрку, v₁ — из суммы всех, v₄ — из суммы четвёрки
known = {place(n): x for n, x in GIVEN.items()}
full, rest = divmod(N, M)
first = dict(known)
first[1] = TOTAL - SUM * full - known[2]
first[4] = SUM - sum(first.values())
row = [first[place(n)] for n in range(1, N + 1)]
assert rest == 2 and all(sum(row[i:i + M]) == SUM for i in range(N - M + 1)) and sum(row) == TOTAL
assert all(row[n - 1] == x for n, x in GIVEN.items())

COL = {1: GOLD, 4: VIOLET}
FILL = {n: COL[place(n)] for n in range(1, N + 1) if place(n) in COL}


def parts(s, last):
    """Скобки под поездом: полные четвёрки с суммой 50 и неполная с подписью last."""
    for i in range(full):
        s += brace(i * M * w + 0.6, (i + 1) * M * w - 0.6, CH + 1.2, str(SUM), BLUE, up=False, size=4)
    return s + brace(full * M * w + 0.6, W - 0.6, CH + 1.2, last, GOLD, up=False, size=4)


V = {}

# условие: только данное; рисунок стоит в узкой колонке справа от условия ⇒ клетки уже, цифры крупнее
u, s = 7, ''
for n in range(1, N + 1):
    s += cell((n - 1) * u, 0, GIVEN.get(n, ''), size=5, w=u, h=9) + txt((n - .5) * u, -2.2, n, MUT, 4.3, '400')
V['Сколько пассажиров едет в каждом из десяти вагонов?'] = fig(
    svg(s, N * u, 9, 'Поезд из десяти вагонов, в двух число пассажиров дано', mw=400, x=-1, pad=1),
    'Вагоны поезда по порядку.')

# две соседние четвёрки
k = M + 1
s = strip([v(n) for n in range(1, k + 1)], {1: GOLD, k: GOLD}, w=w)
s += brace(0.6, M * w - 0.6, CH + 1.2, f'вагоны 1–{M}: {SUM}', BLUE, up=False)
s += brace(w + 0.6, k * w - 0.6, CH + 9.2, f'вагоны 2–{k}: {SUM}', GREEN, up=False)
V['вагоны 2, 3 и 4 у четвёрок 1–4 и 2–5 общие'] = fig(
    svg(s, k * w, CH + 15, 'Две соседние четвёрки вагонов', mw=330), 'Две соседние четвёрки.')

# перенос данных чисел на все места, где они повторяются
vals, fills, arcs = {}, {}, ''
for n, c in zip(sorted(GIVEN), (BLUE, GREEN)):
    path = [p for p in range(1, N + 1) if place(p) == place(n)]
    for p in path:
        vals[p], fills[p] = GIVEN[n], c
        if p != n:
            d = 1 if p > n else -1
            arcs += arrow((n - .5) * w + d, CH + 0.8, (p - .5) * w - d, CH + 0.8, c, bend=-15, uid=f'z50{p}')
V['отнимаем от номера вагона 4 или прибавляем к нему 4'] = fig(
    svg(strip([vals.get(n, '') for n in range(1, N + 1)], fills, w=w) + arcs, W, CH + 8,
        'Число вагона 6 переносится в вагоны 2 и 10, число вагона 7 — в вагон 3', mw=540),
    'Каждая стрелка: на 4 вагона левее или правее.')

# поезд разбит на 4 + 4 + 2
sym = [known.get(place(n), v(place(n))) for n in range(1, N + 1)]
V['в вагонах 9 и 10 столько же пассажиров, сколько в вагонах 1 и 2'] = fig(
    svg(parts(strip(sym, FILL, w=w), f'{v(1)} + {known[2]}'), W, CH + 8,
        'Поезд из 10 вагонов: две полные четвёрки и неполная из двух вагонов', mw=540),
    'В последних двух вагонах осталось одно неизвестное, v₁.')

# готовый поезд
V['Поезд: ' + ', '.join(map(str, row))] = fig(
    svg(parts(strip(row, FILL, w=w), str(sum(row[full * M:]))), W, CH + 8, 'Заполненный поезд', mw=540),
    'Число пассажиров в каждом вагоне.')

save(V, 'T4p-50-1', '_md/T4p-50.md')
