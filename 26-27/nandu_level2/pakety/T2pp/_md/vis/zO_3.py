"""Рисунки условия T2pp-O-3. J = (0, 0), R = (19, 0), N = (22, 8), L = (3, 8); y вверх.
E делит LN как 1 : 2, D делит JN как 3 : 2. Отрезка DR на чертеже условия нет: под формулой он фиолетовый."""
import os
from ris import *
PT = {'J': (0, 0), 'L': (3, 8), 'N': (22, 8), 'R': (19, 0), 'E': (3 + 19 / 3, 8), 'D': (13.2, 4.8)}
f = Ris(PT, ['JL', 'LN', 'NR', 'RJ', 'JN', 'JE'], U=6, mw=460, off={'D': (-1.4, -2.2)})
V = {}
V['в) Чему равна площадь четырёхугольника JENR?'] = f.uslovie()
k = 19 * 22 / (22 ** 2 + 8 ** 2)
H = (22 * k, 8 * k)                                      # основание перпендикуляра из R на JN
s = f.poly('DNR', GREEN, .3) + f.poly('JDR', RED, .42) + f.poly('JNR', GOLD, 0, 1.3) + f.line('D', 'R', VIO, 1.6)
s += f.line('R', H, LAB, .7, True) + f.pryamoy(H, 'R', 'J', LAB)
s += f.txt(((19 + H[0]) / 2, H[1] / 2), 'h', 2.6, 0.6, LAB)
V['S(JDR) : S(JNR) = JD : JN = 3 : 5'] = f.risunok(
    s, f"{cv(VIO, 'DR')} разрезал {cv(GOLD, 'JNR')} на {cv(RED, 'JDR')} и {cv(GREEN, 'DNR')}; высота h из R у {cv(RED, 'JDR')} и {cv(GOLD, 'JNR')} одна")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-O-3.vis.json'))
