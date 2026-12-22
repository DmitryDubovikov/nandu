"""Рисунки условия T2ppp-O-8. Координаты — в метрах, y вверх: газон 5 × 5, клумба 5 × 2; букв на чертеже нет."""
import os
from ris import *
V = {}
PR = lambda x, y, w, h: [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
X2 = 12                                                        # левый край второго участка
GAZ = [PR(2, 2, 5, 5), PR(X2, 2, 5, 5), PR(X2 + 7, 2, 5, 5)]
KL = [PR(2, 7, 5, 2), PR(2, 0, 5, 2), PR(0, 2, 2, 5), PR(7, 2, 2, 5), PR(X2 + 5, 2, 2, 5)]
kr = lambda P: [(P[i], P[(i + 1) % 4]) for i in range(4)]
SEG = [q for P in GAZ + KL for q in kr(P)]
f = Ris({'1': (0, -2), '2': (X2 + 12, 9)}, SEG, U=5, pole=6, mw=560)
f.bukvy = lambda col=MUT: ''                                   # вершины не названы
G1, G2 = [(0, 2), (2, 2), (2, 0), (7, 0), (7, 2), (9, 2), (9, 7), (7, 7), (7, 9), (2, 9), (2, 7), (0, 7)], PR(X2, 2, 12, 5)
podp = lambda col, d=0: ''.join(f.txt(p, t, 0, 0, col, 3.8) for p, t in (((4.5, -1.2 - d), 'первый участок'), ((X2 + 6, .8 - d), 'второй участок')))
slova = lambda col: ''.join(f.txt(p, t, 0, 1, col, 3.6) for p, t in (
    ((4.5, 4.5), 'газон'), ((4.5, 8), 'клумба'), ((4.5, 1), 'клумба'), ((X2 + 2.5, 4.5), 'газон'), ((X2 + 9.5, 4.5), 'газон')))
bok = lambda col: ''.join("<text transform='translate(%s %s) rotate(-90)' y='1' fill='%s' font-size='3.6' text-anchor='middle' font-weight='600'>клумба</text>" % (*f.xy(p), col)
                          for p in ((1, 4.5), (8, 4.5), (X2 + 6, 4.5)))
V['б) Чему равна площадь второго участка?'] = f.uslovie(podp(LAB) + slova(LAB) + bok(LAB))
s = podp(MUT, .9)
for K in (G1, G2):
    for i in range(len(K)):
        p, q = K[i], K[(i + 1) % len(K)]
        d = abs(p[0] - q[0]) + abs(p[1] - q[1])
        if d == 12:                                            # сторона 2b + w: три куска
            t = sorted((p, q)); y = p[1]
            for u, v, c in ((0, 5, BLUE), (5, 7, GOLD), (7, 12, BLUE)):
                s += f.line((X2 + u, y), (X2 + v, y), c, 1.3) + f.met((X2 + u, y), (X2 + v, y), 'b' if c == BLUE else 'w', 'v' if y == 7 else 'n', c)
            continue
        c, m = (BLUE, 'b') if d == 5 else (GOLD, 'w')
        cx, cy = (4.5, 4.5) if K is G1 else (X2 + 6, 4.5)
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        gde = ('v' if my > cy else 'n') if p[1] == q[1] else ('p' if mx > cx else 'l')
        if m == 'w' and gde in 'pl':                           # метка вертикального w — внутри клумбы
            gde = 'l' if gde == 'p' else 'p'
        s += f.line(p, q, c, 1.3) + f.met(p, q, m, gde, c)
V['6b + 2w = 34'] = f.risunok(s, f"По краю первого участка 4{cv(BLUE, 'b')} и 8{cv(GOLD, 'w')}, по краю второго 6{cv(BLUE, 'b')} и 2{cv(GOLD, 'w')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-8.vis.json'))
