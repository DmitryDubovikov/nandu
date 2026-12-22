"""Рисунки T2p-O-1. Координаты в см: AC = 20 горизонтально, угол B прямой (AB = 16, BC = 12), угол ACD прямой (CD = 21, AD = 29)."""
import os
from ris import *
V = {}

PT = {'A': (0, 0), 'B': (12.8, -9.6), 'C': (20, 0), 'D': (20, 21)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'AC'], U=3.2, mw=330, off={'A': (-3.4, 1.2), 'C': (3.4, 1.2)})
V['б) Чему равна площадь ACD?'] = f.uslovie(mw=330)


def vnutr(tri, d=0.6):
    """Контур треугольника, сдвинутый внутрь на d: у общего отрезка AC видны две линии, по одной от каждого куска."""
    P = [PT[q] for q in tri]
    dl = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
    a = [dl(P[1], P[2]), dl(P[0], P[2]), dl(P[0], P[1])]
    c = [sum(a[i] * P[i][j] for i in range(3)) / sum(a) for j in (0, 1)]
    S2 = abs((P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1]))
    k = 1 - d / (S2 / sum(a))
    return [(c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k) for p in P]


s = f.poly(vnutr('ABC'), GREEN, .22, 1.1) + f.poly(vnutr('ACD'), BLUE, .22, 1.1)
s += f.txt((11.5, -4.6), '48', 0, 0, GREEN, 3.8) + f.txt((14, 6.2), '70', 0, 0, BLUE, 3.8)
V['P(ABCD) = P(ABC) + P(ACD) − 2 · AC'] = f.risunok(
    s, f"Вдоль AC идут две линии: одна из периметра {cv(GREEN, 'ABC')}, другая из периметра {cv(BLUE, 'ACD')}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-O-1.vis.json'))
