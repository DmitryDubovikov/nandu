"""Рисунки главы 6. Координаты — в кирпичах (x = 7 см), H = (0, 0), y вверх; вертушка из четырёх деталей 1 × 4 с общей вершиной H."""
import os
from ris import *
V = {}
PT = {'H': (0, 0), 'N': (-4, 0), 'U': (-4, 1), 'E': (0, 1), 'T': (0, 4), 'F': (4, 0), 'J': (0, -4), 'P': (-1, -4), 'M': (-1, 0)}
DET = ['NF', 'NU', 'UE', 'TJ', ('T', (1, 4)), ((1, 4), (1, 0)), ('F', (4, -1)), ((4, -1), (0, -1)), 'JP', 'PM']
f = Ris(PT, DET + ['TF', 'PF', 'PT'], U=9, mw=420, off={'E': (2.8, 0.2), 'H': (2.8, 4.2), 'M': (-2.6, 4)})
V['б) Чему равна площадь треугольника PFT?'] = f.uslovie(mw=400)

xm = f.line('N', 'U', GOLD, 1.6) + f.txt((-4, .5), 'x', 3, 1.1)
det = [[(-4, 0), (0, 0), (0, 1), (-4, 1)], [(0, 0), (1, 0), (1, 4), (0, 4)], [(0, 0), (4, 0), (4, -1), (0, -1)], [(0, 0), (-1, 0), (-1, -4), (0, -4)]]
s = ''.join(f.poly(d, GOLD, .15, .6) for d in det) + xm + f.met('P', 'J', 'x', 'n') + f.met('P', 'M', '4x', 'l')
s += f.met('N', 'H', '4x', 'n', t=.4) + f.met('H', 'F', '4x', 'v', t=.55) + f.met('H', 'T', '4x', 'p', t=.6) + f.met('H', 'J', '4x', 'p', t=.8)
V['NU = HE = PJ = x, NH = HF = HT = HJ = PM = 4x.'] = f.risunok(s, f"{cv(GOLD, 'x')} — короткая сторона детали")

s = f.poly('NHEU', BLUE, .4) + f.poly('HFT', GREEN, .4) + f.line('H', 'E', INK, 1.6) + xm
s += f.met('N', 'H', '4x', 'n', BLUE, t=.4) + f.met('H', 'F', '4x', 'v', GREEN, t=.55) + f.met('H', 'T', '4x', 'p', GREEN, t=.6)
V['HFT прямоугольный: катеты HF = 4x и HT = 4x.'] = f.risunok(s, f"а) площадь пятиугольника NUETF: {cv(BLUE, 'NHEU')} и {cv(GREEN, 'HFT')}")

s = f.poly('PFT', VIO, .22) + f.line('H', 'F', INK, 1.4) + f.line('H', 'T', INK, 1.4) + f.line('H', 'P', INK, 1.4, True) + xm
V['Отрезки HP, HF и HT режут PFT на три треугольника: HFT, PHF и PHT.'] = f.risunok(s, f"из H идут отрезки к вершинам {cv(VIO, 'PFT')}")

s = f.poly('HFT', GREEN, .4) + f.poly('PHF', BLUE, .4) + f.poly('PHT', RED, .35)
s += f.line('P', 'M', BLUE, 1, True) + f.line('M', 'H', BLUE, .7, True) + f.pryamoy('M', 'P', 'H', BLUE) + f.met('P', 'M', '4x', 'l', BLUE)
s += f.line('H', 'J', RED, .7, True) + f.line('P', 'J', RED, 1, True) + f.pryamoy('J', 'P', 'H', RED) + f.met('P', 'J', 'x', 'n', RED)
s += f.met('H', 'F', '4x', 'v', INK, t=.55) + f.met('H', 'T', '4x', 'p', INK, t=.6) + xm
V['высота PHT к основанию HT равна PJ = x.'] = f.risunok(s, f"б) площадь треугольника PFT: {cv(GREEN, 'HFT')}, {cv(BLUE, 'PHF')} с высотой PM и {cv(RED, 'PHT')} с высотой PJ")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_06.vis.json'))
