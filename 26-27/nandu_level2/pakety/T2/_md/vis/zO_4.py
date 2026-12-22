"""Рисунки T2-O-4. Координаты в см: A = (0, 0), AB = 26 горизонтально, AJ = 6, y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (26, 0), 'C': (26, 4), 'D': (20, 4), 'E': (20, 9), 'F': (14, 9), 'G': (14, 14), 'H': (6, 14), 'I': (6, 6), 'J': (0, 6)}
M, N = (26, 14), (0, 14)
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EF', 'FG', 'GH', 'HI', 'IJ', 'JA'], U=3.2, mw=400,
        off={'D': (-2.6, 4), 'E': (-2.6, 4), 'F': (-2.6, 4), 'G': (0, -2.2), 'I': (2.6, 4)})
V = {}
V['б) Чему равна длина отрезка HI?'] = f.uslovie(mw=400)

# стороны ступенек — сплошные, их новые места на прямоугольнике ABMN — пунктир того же цвета
s = ''.join(f.line(a, b, INK, 1.2) for a, b in ('AB', 'AJ', 'GH', 'BC'))
s += ''.join(f.line(a, b, BLUE, 1.3) for a, b in ('CD', 'EF', 'IJ')) + ''.join(f.line(a, b, GREEN, 1.3) for a, b in ('DE', 'FG', 'HI'))
for a, b, n in ((N, (6, 14), 'IJ'), ((14, 14), (20, 14), 'EF'), ((20, 14), M, 'CD')):
    s += f.line(a, b, BLUE, 1.1, True) + f.met(a, b, n, 'v', BLUE)
s += f.line((26, 4), (26, 9), GREEN, 1.1, True) + f.line((26, 9), M, GREEN, 1.1, True) + f.line((0, 6), N, GREEN, 1.1, True)
s += f.zas((20, 14), False, LAB, 1.1, .5) + f.zas((26, 9), True, LAB, 1.1, .5)
s += f.txt((26, 6.5), 'DE', 4.4, 1.1, GREEN) + f.txt((26, 11.5), 'FG', 4.4, 1.1, GREEN) + f.txt((0, 10), 'HI', -4, 1.1, GREEN)
s += f.met('A', 'B', '26', 'n', LAB) + f.met('A', 'J', '6', 'l', LAB)
for p, n, dx in ((M, 'M', 3.2), (N, 'N', -3.2)):
    X, Y = f.xy(p)
    s += f"<circle cx='{X}' cy='{Y}' r='0.75' fill='{MUT}'/>" + f.txt(p, n, dx, -2.2, MUT, 3.4)
V['P(ABCDEFGHIJ) = 2 · (AB + BM) = 2 · (26 + BM) = 80'] = f.risunok(
    s, f"{cv(BLUE, 'CD, EF и IJ')} сдвинули вверх, {cv(GREEN, 'DE и FG')} сдвинули вправо, {cv(GREEN, 'HI')} сдвинули влево.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2-O-4.vis.json'))
