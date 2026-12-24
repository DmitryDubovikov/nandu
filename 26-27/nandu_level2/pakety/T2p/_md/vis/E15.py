"""Рисунки главы 15. Координаты — в см: AB = 18, AD = 12, AE = CD = 15; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (18, 0), 'C': (15, 12), 'D': (0, 12), 'E': (15, 0), 'O': (7.5, 6)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'AC', 'DE'], U=11 / 3, mw=400, off={'O': (0, -2.6)})
V = {}
V['б) Чему равна площадь EBCO?'] = f.uslovie(mw=380)
H = (7.5, 0)      # основание высоты из O

s = f.poly('AEO', BLUE, .4) + f.line('O', H, RED, .9, True) + f.pryamoy(H, 'O', 'E') + f.txt((7.5, 2.4), '?', 2.4, 0, RED)
V['берём основание AE и высоту из O.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'AEO')}", niz=6)

# рамка: прямоугольник AECD, его диагонали, прямая через середины AD и CE, высота O над AE
s = f.poly('AECD', VIO, .13, 1.0) + f.line('E', 'C', VIO, 1.2, True) + f.line('A', 'C', VIO, 1.2) + f.line('D', 'E', VIO, 1.2)
s += f.line((7.5, 12), H, MUT, .5, True) + f.line((0, 6), (15, 6), MUT, .5, True) + f.line('O', H, RED, 1.2) + f.pryamoy(H, 'O', 'E')
f.off['O'] = (2.2, -3.7)
s += f.met('O', H, '6', 'p', RED) + f.met('A', (0, 6), '6', 'l', RED) + f.met((0, 6), 'D', '6', 'l', RED)
s += f.zas((0, 6), True, RED) + f.pryamoy('A', 'D', 'E') + f.pryamoy('D', 'A', 'C')
V['AD : 2 = 12 : 2 = 6'] = f.risunok(s, f"прямоугольник {cv(VIO, 'AECD')}: пунктиром показаны оба сгиба, {cv(RED, 'красным')} — высота AEO", niz=6)

f.off['O'] = (0, -2.6)
s = f.poly('AEO', BLUE, .15, .6) + f.poly('EBCO', GREEN, .4) + f.razmer('A', 'B', '18', 9, GREEN)
s += f.line('C', 'E', RED, 1.1, True) + f.pryamoy('E', 'C', 'A') + f.met('C', 'E', '12', 'l', RED, t=.42) + f.met('A', 'D', '12', 'l', RED)
V['у треугольника ABC основание AB и высота CE = 12.'] = f.risunok(s, f"б) площадь {cv(GREEN, 'EBCO')}: ABC без {cv(BLUE, 'AEO')}, {cv(RED, 'высота')} ABC — отрезок CE", niz=6)

s = f.line('A', 'E', BLUE, 1.4) + f.line('E', 'B', GOLD, 1.4) + f.met('A', 'E', '15', 'n', BLUE) + f.met('E', 'B', '3', 'n') + f.razmer('A', 'B', '18', 9, INK)
V['AE = AB − EB = 18 − 3 = 15'] = f.risunok(s, f"{cv(BLUE, 'AE')} — это AB без {cv(GOLD, 'EB')}", niz=6)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_15.vis.json'))
