"""Рисунок условия T4p-O-6: первые три ряда трибуны, места пронумерованы подряд."""
from ris import *

ROWS, GAP = 3, 4
W = 2 * ROWS * CW
s, num = '', 0
for r in range(1, ROWS + 1):
    x0, y = W / 2 - r * CW, (ROWS - r) * (CH + GAP)      # ряд 1 внизу, у сцены
    for j in range(2 * r):
        num += 1
        s += cell(x0 + j * CW, y, num, w=CW, h=CH)
    s += txt(-4, y + CH / 2 + 1.4, f'ряд {r}', MUT, 4, '400', 'end')
yb = ROWS * (CH + GAP) + 1
s += rect(W / 2 - 16, yb, 32, 7, None, stroke=MUT, sw=0.4, rx=1) + txt(W / 2, yb + 4.9, 'сцена', MUT, 4, '400')

V = {'В каком ряду находится место 500 и какое оно по счёту в своём ряду, если считать слева?': fig(
    svg(s, W, yb + 7, 'Первые три ряда трибуны с номерами мест', mw=380, x=-18, y=-2, pad=3),
    'Первые три ряда трибуны.')}
save(V, 'T4p-O-6', '_md/T4p-O.md')
