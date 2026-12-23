"""Рисунки условия T2pp-O-8. Квадрат HKRW 6 × 6 (единица — 4 см), D, F, P, T на его сторонах; y вверх."""
import os
from ris import *
PT = {'H': (0, 0), 'K': (6, 0), 'R': (6, 6), 'W': (0, 6), 'D': (3, 0), 'F': (6, 4), 'P': (5, 6), 'T': (0, 1)}
f = Ris(PT, ['HK', 'KR', 'RW', 'WH', 'DF', 'FP', 'PT', 'TD'], U=11, mw=290)
V = {'б) Какую долю площади HKRW составляет площадь DFPT?': f.uslovie()}
KUSKI = [('HDT', VIO), ('DKF', GREEN), ('FRP', RED), ('PWT', GOLD)]
s = ''.join(f.poly(p, c, .35, .7) for p, c in KUSKI) + f.poly('DFPT', BLUE, .45)
V['S(DFPT) = S(HKRW) − S(HDT) − S(DKF) − S(FRP) − S(PWT)'] = f.risunok(
    s, f"{cv(BLUE, 'DFPT')} — это HKRW без {', '.join(cv(c, p) for p, c in KUSKI)}.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-8.vis.json'))
