"""Глава 3 учебника Т4′: камера хранения, 4 строки, числа 5, 10, 15, … (нечётный столбец — строки 1–4 вниз,
чётный — строки 3, 2 вверх). Числа ставит программа по схеме условия, подряд от столбца 1."""
from ris import *

T, num = {}, 0
for x in range(1, 90):
    for r in ((1, 2, 3, 4) if x % 2 else (3, 2)):
        num += 5
        T[r, x] = num
val = lambda r, x: T.get((r, x), '')
V = {}


def dva(near, far, hot, label, uid):
    """Столбцы near из начала и far далеко справа; hot — выделенные места (строка, столбец), дуга с подписью."""
    k = len(near)
    x2 = k * CW + 24
    h = lambda r, x: (r, x) in hot
    f = lambda r, x: GOLD if (r, x) in hot else None
    s = table(4, k, val, f, cstart=near[0], hi=h)
    s += table(4, k, val, f, x0=x2, cstart=far[0], hi=h, rowlab=False)
    s += txt(k * CW + 12, 2 * CH + 1.4, '…', MUT, 5)
    a, b = (near.index(hot[0][1]) + .5) * CW, x2 + (far.index(hot[-1][1]) + .5) * CW
    s += arrow(a, -6, b, -6, bend=8, uid=uid) + txt((a + b) / 2, -12, label, GOLD, 3.6, '700')
    return svg(s, x2 + k * CW, 4 * CH, label, mw=430, y=-17)


V['В камере хранения на вокзале ячейки стоят в четыре ряда'] = fig(
    svg(table(4, 6, val, dots=True), 6 * CW + 6, 4 * CH, 'Таблица 4 × 6 с числами 5, 10, 15, …, 90', mw=480),
    'Слева номера строк, сверху номера столбцов.')

s = table(4, 6, val, lambda r, x: GOLD if x in (1, 3) else None, dots=True)
s += arrow(.5 * CW, -6, 2.5 * CW, -6, bend=7, uid='p') + txt(1.5 * CW, -11.3, '+ 30', GOLD, 4, '700')
V['в каждой строке следующее число на 30 больше предыдущего'] = fig(
    svg(s, 6 * CW + 6, 4 * CH, 'Столбцы 1 и 3 выделены, числа больше на 30', mw=480, y=-16),
    'Столбец 3 устроен как столбец 1, каждое число больше на 30.')

V['Место 500: строка 4'] = fig(dva([1, 2], [33, 34], [(4, 1), (4, 33)], '16 периодов: + 16 · 30', 'a'))
V['Место 1230: строка 2'] = fig(dva([1, 2], [81, 82], [(2, 2), (2, 82)], '40 периодов: + 40 · 30', 'b'))
V['Числа столбца 21 = 305'] = fig(dva([1, 2], [21, 22], [(r, 1) for r in range(1, 5)] + [(r, 21) for r in range(1, 5)],
                                      '10 периодов: + 10 · 30', 'v'))
save(V, 'T4p_glava_03', 'T4p_stranica.md')
