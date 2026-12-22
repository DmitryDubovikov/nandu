"""Рисунки условия T2ppp-O-4. Координаты — в сантиметрах, y вверх: BKRU 30 × 12, дощечка 6 × 4."""
import os
from ris import *
V = {}
PT = {'B': (0, 0), 'K': (30, 0), 'R': (30, 12), 'U': (0, 12), 'F': (30, 4), 'M': (12, 12), 'T': (0, 8)}
STOR = ['BF', 'FM', 'MT', 'TB']
SEG = ['BK', 'KR', 'RU', 'UB'] + STOR
f = Ris(PT, SEG, U=3.2, mw=460)
doski = lambda col, w: ''.join(f.line((x, 0), (x, 12), col, w) for x in (6, 12, 18, 24)) + ''.join(f.line((0, y), (30, y), col, w) for y in (4, 8))
V['б) Чему равна площадь BKRMT?'] = f.uslovie(doski('#8b9aab', .35))
s = ''.join(f.poly(P, BLUE, .4, .7) for P in ('BKF', 'FRM', 'MUT')) + f.poly('BFMT', GOLD, .3, 1.2)
V['S(BFMT) = S(BKRU) − S(BKF) − S(FRM) − S(MUT)'] = f.risunok(
    s, f"{cv(GOLD, 'BFMT')} — это BKRU без {cv(BLUE, 'трёх треугольников')}", fon=doski(DIM, .3))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-O-4.vis.json'))
