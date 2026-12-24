"""Рисунки главы 4 «Сумма любых нескольких чисел подряд одинакова»: лестница из 11 ступенек, сумма любых трёх подряд 20."""
from ris import *

N, M, SUM = 11, 3, 20
GIVEN = {2: 5, 9: 8}
W = N * CW
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
v = lambda n: 'v' + str(n).translate(SUB)

# лестница по закону условия: данные числа — в первую тройку, недостающее — из суммы тройки
first = {(n - 1) % M + 1: x for n, x in GIVEN.items()}
first.update({i: SUM - sum(first.values()) for i in range(1, M + 1) if i not in first})
row = [first[(n - 1) % M + 1] for n in range(1, N + 1)]
assert all(sum(row[i:i + M]) == SUM for i in range(N - M + 1)) and all(row[n - 1] == x for n, x in GIVEN.items())

V = {}

# условие: только данное
V['Какое число написано на каждой из одиннадцати ступенек?'] = fig(
    svg(strip([GIVEN.get(n, '') for n in range(1, N + 1)]), W, CH, 'Одиннадцать ступенек, два числа даны'),
    'Ступеньки лестницы по порядку.')

# две соседние тройки: скобки разного цвета, общие ступеньки залиты
shared = [n for n in range(2, M + 1)]
fills = {n: GREEN for n in shared}
fills.update({1: GOLD, M + 1: GOLD})
s = strip([v(n) for n in range(1, N + 1)], fills)
s += brace(0.6, M * CW - 0.6, -5.6, f'тройка 1–{M}: {SUM}', BLUE)
s += brace(CW + 0.6, (M + 1) * CW - 0.6, CH + 1.2, f'тройка 2–{M + 1}: {SUM}', VIOLET, up=False)
V['ступеньки 2 и 3 у троек 1–3 и 2–4 общие'] = fig(
    svg(s, W, CH + 8, 'Две соседние тройки ступенек', y=-14),
    'Соседние тройки 1–3 и 2–4: общие ступеньки зелёные, крайние жёлтые.')

# перенос числа 8 в первую тройку
src = max(GIVEN)
path = list(range(src, 0, -M))
s = strip([GIVEN.get(n, GIVEN[src] if n in path else '') for n in range(1, N + 1)],
          {n: GOLD for n in path})
for i, (p, q) in enumerate(zip(path, path[1:])):
    s += arrow((p - .5) * CW - 1, CH + 0.8, (q - .5) * CW + 1, CH + 0.8, GOLD, bend=-10, uid=f'e04{i}')
    s += txt(((p + q) / 2 - .5) * CW, CH + 10, f'− {M}', GOLD, 3.4)
V['9 → 6 → 3'] = fig(
    svg(s, W, CH + 9, 'Число 8 переносится со ступеньки 9 на ступеньки 6 и 3'),
    'Число 8 со ступеньки 9 переходит на ступеньки 6 и 3.')

# готовая лестница, периоды скобками
s = strip(row, [[GOLD, BLUE, GREEN][(n - 1) % M] for n in range(1, N + 1)])
for i in range(0, N - M + 1, M):
    s += brace(i * CW + 0.6, (i + M) * CW - 0.6, CH + 1.2, 'период', MUT, up=False)
s += brace(9 * CW + 0.6, W - 0.6, CH + 1.2, 'ещё 2', GOLD, up=False)
V['Лестница: ' + ', '.join(map(str, row))] = fig(
    svg(s, W, CH + 8, 'Заполненная лестница'), 'После трёх целых троек поместились только 7 и 5.')

save(V, 'T4p_glava_04', 'T4p_stranica.md')
