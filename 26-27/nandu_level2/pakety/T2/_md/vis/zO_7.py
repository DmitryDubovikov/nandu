"""Рисунки T2-O-7. Координаты в см: BC = 12 горизонтально, AB = 15, AC = 13; ACDE — квадрат на AC снаружи треугольника."""
import os
from ris import *
xa = 25 / 3                                   # AB = 15, AC = 13
ya = (225 - xa ** 2) ** .5
PT = {'A': (xa, ya), 'B': (0, 0), 'C': (12, 0), 'D': (12 + ya, 12 - xa), 'E': (xa + ya, ya + 12 - xa)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EA', 'AC'], U=4, mw=340,
        off={'A': (-2.4, -2), 'C': (0.6, 4.6), 'D': (3.4, 1.6), 'E': (0.8, -2.2)})
V = {}
V['б) Чему равна сумма длин AB и BC?'] = f.uslovie()

s = f.poly('ABC', LAB, .1, 0) + f.poly('ACDE', BLUE, .15, 0) + f.line('A', 'B', LAB, 1.3) + f.line('B', 'C', LAB, 1.3)
s += f.line('A', 'C', RED, 1.2, True) + ''.join(f.line(a, b, BLUE, 1.4) for a, b in ('CD', 'DE', 'EA'))
V['P(ABCDE) − P(ABC) = CD + DE + EA − AC = 3 · AC − AC = 66 − 40'] = f.risunok(
    s, f"{cv(LAB, 'Общие')} отрезки исчезнут, {cv(BLUE, 'CD, DE, EA')} добавлены, {cv(RED, 'AC')} закрыт.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-O-7.vis.json'))
