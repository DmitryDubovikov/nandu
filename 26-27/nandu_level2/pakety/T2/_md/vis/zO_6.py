"""T2-O-6: сверху вниз — равносторонний ABF, прямоугольник BCEF, треугольник CDE. Координаты в см, y вверх."""
from ris import *
PT = {'A': (4.5, 16 + 9 * 3 ** .5 / 2), 'B': (9, 16), 'C': (9, 0), 'D': (4.5, -(13 ** 2 - 4.5 ** 2) ** .5), 'E': (0, 0), 'F': (0, 16)}
f = Ris(PT, ['AB', 'BF', 'FA', 'BC', 'CE', 'EF', 'CD', 'DE'], U=2.7, mw=190,
        off={'A': (0, -2.2), 'D': (0, 4.6)})
V = {'б) Чему равен периметр ABCDEF?': f.uslovie(mw=180)}
s = ''.join(f.line(a, b, BLUE, 1.3) for a, b in ('AB', 'BF', 'FA'))
s += f.txt((4.5, 18), 'P = 27', col=BLUE, size=2.8)
s += f.txt((6.75, 19.9), '?', 3, 0, RED, 4)
V['P(ABF) = 3 · AB = 27'] = f.risunok(s, f"В периметре {cv(BLUE, 'ABF')} неизвестна одна длина: {cv(RED, 'AB')}.")
zapisat(V, __file__.replace('vis/zO_6.py', 'T2-O-6.vis.json'))
