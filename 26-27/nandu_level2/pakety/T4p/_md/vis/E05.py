"""Рисунки главы 5 «Сумма повторяющихся чисел»: 14 банок с монетами, в любых пяти подряд 40, всего 113."""
from ris import *

N, M, SUM, TOTAL = 14, 5, 40, 113
GIVEN = {7: 9, 8: 6, 14: 10}
W = N * CW
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
v = lambda n: 'v' + str(n).translate(SUB)
place = lambda n: (n - 1) % M + 1

# ряд по закону условия: данные числа — в первую пятёрку, v₁ — из суммы всех, v₅ — из суммы пятёрки
known = {place(n): x for n, x in GIVEN.items()}
full, rest = divmod(N, M)
first = dict(known)
first[1] = TOTAL - SUM * full - sum(known[i] for i in range(2, rest + 1))
first[M] = SUM - sum(first.values())
row = [first[place(n)] for n in range(1, N + 1)]
assert all(sum(row[i:i + M]) == SUM for i in range(N - M + 1)) and sum(row) == TOTAL
assert all(row[n - 1] == x for n, x in GIVEN.items())

COL = {1: GOLD, M: VIOLET}


def parts(s, last):
    """Скобки под полоской: полные пятёрки с суммой 40 и неполная с подписью last."""
    for i in range(full):
        s += brace(i * M * CW + 0.6, (i + 1) * M * CW - 0.6, CH + 1.2, str(SUM), BLUE, up=False, size=4)
    return s + brace(full * M * CW + 0.6, W - 0.6, CH + 1.2, last, GOLD, up=False, size=4)


V = {}

# условие: только данное
V['Сколько монет лежит в каждой из четырнадцати банок?'] = fig(
    svg(strip([GIVEN.get(n, '') for n in range(1, N + 1)]), W, CH, 'Четырнадцать банок, в трёх число монет дано', mw=680),
    'Банки на полке по порядку.')

# перенос данных чисел в первую пятёрку
cols = {n: c for n, c in zip(sorted(GIVEN), (BLUE, GREEN, GOLD))}
vals, fills, arcs = {}, {}, ''
for n, c in cols.items():
    path = list(range(n, 0, -M))
    for p in path:
        vals[p], fills[p] = GIVEN[n], c
    for p, q in zip(path, path[1:]):
        arcs += arrow((p - .5) * CW - 1, CH + 0.8, (q - .5) * CW + 1, CH + 0.8, c, bend=-14, uid=f'e05{p}')
V['отнимаем от номера банки по 5, пока не попадём в банки 1–5'] = fig(
    svg(strip([vals.get(n, '') for n in range(1, N + 1)], fills) + arcs, W, CH + 8,
        'Числа банок 7, 8 и 14 переносятся в банки 2, 3 и 4', mw=680),
    'Каждая стрелка: на 5 банок левее.')

# ряд разбит на 5 + 5 + 4
sym = [known.get(place(n), v(place(n))) for n in range(1, N + 1)]
V['в банках 11, 12, 13, 14 столько же монет, сколько в банках 1, 2, 3, 4'] = fig(
    svg(parts(strip(sym, {n: COL[place(n)] for n in range(1, N + 1) if place(n) in COL}),
              ' + '.join(map(str, sym[:rest]))), W, CH + 8,
        'Ряд из 14 банок: две полные пятёрки и неполная из четырёх банок', mw=680),
    'В последнюю четвёрку попало только одно неизвестное, v₁.')

# готовый ряд
V['Ряд банок: ' + ', '.join(map(str, row))] = fig(
    svg(parts(strip(row, {n: COL[place(n)] for n in range(1, N + 1) if place(n) in COL}), str(sum(row[full * M:]))),
        W, CH + 8, 'Заполненный ряд банок', mw=680), 'Число монет в каждой банке.')

save(V, 'T4p_glava_05', 'T4p_stranica.md')
