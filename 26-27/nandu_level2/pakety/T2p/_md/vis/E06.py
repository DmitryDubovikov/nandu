"""Рисунки главы 6. Координаты — в сантиметрах: AB = 54, AD = 40, x = 6; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (54, 0), 'C': (54, 40), 'D': (0, 40), 'E': (24, 0), 'F': (0, 18)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'FE', 'EC', 'CF'], U=1.25, mw=400)
V = {}
V['б) Чему равна площадь CDFE?'] = f.uslovie(mw=380)

xm = f.line('A', (6, 0), GOLD, 1.6) + f.txt((3, 0), 'x', 0, 4.4)      # исходное место x — у A
zs = ''.join(f.zas((i, 0)) for i in range(6, 54, 6) if i != 24)
s = xm + zs + f.met('A', 'E', '4x', 'n') + f.met('E', 'B', '5x', 'n') + f.met('A', 'F', '3x', 'l') + f.met('D', 'C', '9x', 'v')
V['x = AE : 4, на стороне AB девять кирпичей.'] = f.risunok(s)

s = f.poly('CDFE', BLUE, .12, 0) + f.line('C', 'D', BLUE) + f.line('D', 'F', BLUE) + f.line('F', 'E', RED, 1.3) + f.line('E', 'C', GREEN, 1.3) + xm
V['а FE и EC наклонные.'] = f.risunok(s, f"а) периметр CDFE: наклонные {cv(RED, 'FE')} и {cv(GREEN, 'EC')}")
s = f.poly('CEF', VIO, .4) + f.poly('CDF', BLUE, .35) + f.txt((26, 19), '750', 0, 1.2, VIO) + xm
V['и треугольник CDF с прямым углом D прямоугольника ABCD.'] = f.risunok(s, f"б) площадь CDFE = {cv(VIO, 'CEF')} + {cv(BLUE, 'CDF')}")

s = f.poly('CEF', VIO, .25, 0) + f.line('E', 'B', RED, 1.3) + f.line('F', 'E', RED, 1.3) + f.line('E', 'C', GREEN, 1.3) + f.pryamoy('E', 'F', 'C', INK, 2.6)
s += f.met('E', 'B', '5x', 'n', RED) + f.txt((12, 9), '5x', 3.4, -1.6, RED) + f.txt((26, 19), '750', 0, 1.2, VIO) + f.txt((39, 20), 'EC = ?', 8, 1.6, GREEN) + xm
V['EF измерен кирпичами, а EC найдём из площади CEF.'] = f.risunok(s, f"{cv(RED, 'EF = EB')}; {cv(GREEN, 'EC')} — катет треугольника {cv(VIO, 'CEF')}")

s = f.poly('AEF', GOLD, .3) + f.met('A', 'E', '4x', 'n') + f.met('A', 'F', '3x', 'l') + xm
V['прямоугольный треугольник с катетами AE = 4x и AF = 3x.'] = f.risunok(s, f"площадь {cv(GOLD, 'AEF')}")
s = f.line('C', 'D', BLUE) + f.line('D', 'F', BLUE) + f.line('F', 'E', RED, 1.3) + f.line('E', 'C', GREEN, 1.3) + f.poly('CEF', VIO, .2, 0) + f.poly('CDF', BLUE, .2, 0)
s += f.met('D', 'C', '54', 'v', BLUE) + f.met('F', 'D', '22', 'l', BLUE) + f.met('A', 'F', '18', 'l') + f.txt((12, 9), '30', 3.4, -1.6, RED) + f.txt((39, 20), '50', 4.6, 1.6, GREEN) + xm
V['DF = AD − AF = AD − 3x = 40 − 18 = 22'] = f.risunok(s, 'все длины в сантиметрах')
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_06.vis.json'))
