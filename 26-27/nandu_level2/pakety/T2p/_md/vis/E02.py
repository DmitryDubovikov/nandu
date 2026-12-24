"""Рисунки главы 2. Координаты — в кирпичах x: AB = 8, BE = 6, BG = 5, CG = 2; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (8, 0), 'C': (8, 7), 'D': (0, 7), 'E': (14, 0), 'F': (14, 5), 'G': (8, 5)}
f = Ris(PT, ['AE', 'BC', 'CD', 'DA', 'EF', 'GF', 'DB', 'DG', 'DF'], U=5, mw=440, off={'G': (3.2, 4.2)})
V = {}
V['б) Чему равна площадь DBG?'] = f.uslovie(mw=400)

G = f.setka(0, 0, 8, 7) + f.setka(8, 0, 14, 5)
xm = f.line('A', (1, 0), GOLD, 1.6) + f.txt((0.5, 0), 'x', 0.8, 4.4)      # место x — у A
CGm = lambda col: f.met('C', 'G', '2x', 'p', col, t=.3)
s = xm + f.met('A', 'B', '8x', 'n') + f.met('B', 'E', '6x', 'n') + f.met('D', 'C', '8x', 'v')
s += f.met('G', 'F', '6x', 'n') + CGm(GOLD) + f.met('B', 'G', '5x', 'p')
V['DC = 8x, GF = 6x, сетка с шагом x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = CG : 2", fon=G)

# а) прямые DC и GF параллельны: расстояние от D и от C до прямой GF одно и то же
s = f.poly('DGF', BLUE, .4) + f.line((0, 5), 'G', BLUE, .6, True) + f.line('G', 'F', BLUE, 1.4)
s += f.line('D', 'C', INK, .7) + f.line('D', (0, 5), RED, 1.1, True) + f.line('C', 'G', RED, 1.3)
s += f.pryamoy('G', 'C', 'F') + f.pryamoy('C', 'D', 'G') + f.pryamoy((0, 5), 'D', 'G')
s += f.txt((0, 5), 'H', -3.2, 3.7, LAB, 3.4)
s += f.met('D', (0, 5), '2x', 'l', RED) + CGm(RED) + f.met('G', 'F', '6x', 'n', BLUE) + xm
V['высота из D равна CG = 2x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'DGF')}: основание GF, {cv(RED, 'высота DH')} равна CG")

# б) перпендикуляр DC падает на продолжение BG
s = f.poly('DBG', GREEN, .4) + f.line('B', 'G', GREEN, 1.4) + f.line('G', 'C', GREEN, .8, True)
s += f.line('D', 'C', RED, 1.3) + f.pryamoy('C', 'D', 'G') + f.met('D', 'C', '8x', 'v', RED) + f.met('B', 'G', '5x', 'p', GREEN) + xm
V['отрезок DC = 8x, высота падает на продолжение BG за точку G.'] = f.risunok(s, f"б) площадь {cv(GREEN, 'DBG')}: основание BG, {cv(RED, 'высота')} DC")

s = f.poly('ABCD', VIO, .12, 1.1) + f.met('A', 'B', '8x', 'n', VIO) + f.met('A', 'D', '7x', 'l', VIO)
s += f.met('D', 'C', '8x', 'v', VIO) + CGm(VIO) + f.met('B', 'G', '5x', 'p', VIO) + xm
V['точка G делит BC на отрезки BG = 5x и CG = 2x ⇒ BC = 7x.'] = f.risunok(s, f"периметр {cv(VIO, 'ABCD')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_02.vis.json'))
