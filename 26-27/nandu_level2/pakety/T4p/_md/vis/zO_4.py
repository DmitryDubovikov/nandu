"""Рисунок условия T4p-O-4: тридцать пластинок ксилофона, на трёх числа даны, у пластинок 10–12 дана сумма."""
from ris import *

N, GIVEN, TRIO, TRIO_SUM, ASK = 30, {15: 4, 20: 9, 28: 6}, (10, 12), 23, 30
W, H0, STEP = N * CW, 40, 0.6            # пластинки слева направо чуть короче
top = lambda n: (n - 1) * STEP / 2
s = ''
for n in range(1, N + 1):
    x, y, h = (n - 1) * CW, top(n), H0 - (n - 1) * STEP
    s += rect(x + 0.7, y, CW - 1.4, h, BLUE, 0.16, DIM, 0.5, rx=1.5)
    s += txt(x + CW / 2, -3, n, MUT, 6.7, '500')
    v = GIVEN.get(n, '?' if n == ASK else '')
    if v != '':
        s += txt(x + CW / 2, H0 / 2 + 2.6, v, LAB, 8.3, '700')
s += brace((TRIO[0] - 1) * CW + 1, TRIO[1] * CW - 1, H0 + 1, f'сумма {TRIO_SUM}', LAB, up=False, size=7)

V = {'Какое число написано на пластинке 30?': fig(
    svg(s, W, H0 + 12, 'Тридцать пластинок ксилофона, на пластинках 15, 20 и 28 числа даны', mw=860, x=-2, y=-11, pad=2),
    'Пластинки ксилофона по порядку.')}
save(V, 'T4p-O-4', '_md/T4p-O.md')
