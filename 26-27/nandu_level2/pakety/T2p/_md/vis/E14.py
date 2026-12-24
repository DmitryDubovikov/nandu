"""Рисунки главы 14. Координаты — в кирпичах x = AB : 15; A = (0, 0), y вверх. AEGF зелёный, ADF синий, EBG красный."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (15, 0), 'C': (15, 9), 'D': (0, 9), 'E': (5, 0), 'F': (10, 12), 'G': (15, 12)}
f = Ris(PT, ['AB', 'BG', 'CD', 'DA', 'EG', 'GF', 'FA', 'DF'], U=5, mw=400, off={'C': (3.2, 1.2), 'D': (-3.2, 1.2)})
V = {}
V['б) Чему равна площадь ADF?'] = f.uslovie(mw=380)
xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0, 4.4)
s = xm + f.met('A', 'E', '5x', 'n', t=.6) + f.met('E', 'B', '10x', 'n') + f.razmer('A', 'B', '15x', 9)
s += f.met('A', 'D', '9x', 'l') + f.met('B', 'C', '9x', 'p') + f.met('C', 'G', '3x', 'p') + f.txt('F', '?', 3.2, -2.2, RED, 3.8)
V['AB = 15x, AD = 9x, CG = 3x, а расстояние от F до прямой AD пока неизвестно.'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 15. На каком расстоянии от прямой AD стоит {cv(RED, 'F')}?", niz=6)
# приём: AE и FG — равные параллельные стороны; расстояние от F до прямой AD
s = f.poly('AEGF', GREEN, .18, .6) + f.line((0, 9), (0, 12), MUT, .5, True) + f.line((0, 12), 'F', BLUE, 1, True) + f.pryamoy((0, 12), 'A', 'F', BLUE)
s += f.line('A', 'E', GREEN, 1.6) + f.line('F', 'G', GREEN, 1.6) + f.met('A', 'E', '5x', 'n', GREEN, t=.6) + f.met('F', 'G', '5x', 'v', GREEN)
s += f.met((0, 12), 'F', '10x', 'v', BLUE) + f.razmer((0, 12), 'G', '15x', -8, MUT) + xm
V['FG параллельна AB, а AB ⊥ AD ⇒ от F до прямой AD на 5x меньше, чем от G.'] = f.risunok(s, f"{cv(GREEN, 'FG')} равна и параллельна {cv(GREEN, 'AE')}; {cv(BLUE, 'от F до прямой AD')} 10x.", verh=5)
s = f.poly('ADF', BLUE, .4) + f.line((0, 9), (0, 12), MUT, .5, True) + f.line((0, 12), 'F', BLUE, .9, True) + f.pryamoy((0, 12), 'A', 'F', BLUE)
s += f.met('A', 'D', '9x', 'l', BLUE) + f.met((0, 12), 'F', '10x', 'v', BLUE) + xm
V['у треугольника ADF основание AD = 9x, а высота из F равна 10x.'] = f.risunok(s, f"б) площадь {cv(BLUE, 'ADF')}")
s = f.line('A', 'E', GREEN, 1.4) + f.line('F', 'G', GREEN, 1.4) + f.met('A', 'E', '5x', 'n', GREEN, t=.6) + f.met('F', 'G', '5x', 'v', GREEN) + xm
V['сторона FG равна противоположной стороне AE = 5x.'] = f.risunok(s, f"а) длина {cv(GREEN, 'FG')}")
s = f.poly('EBG', RED, .35) + f.met('E', 'B', '10x', 'n', RED) + f.met('B', 'G', '12x', 'p', RED) + f.pryamoy('B', 'E', 'G', RED) + xm
V['с катетами EB = 10x и BG = 12x.'] = f.risunok(s, f"треугольник {cv(RED, 'EBG')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_14.vis.json'))
