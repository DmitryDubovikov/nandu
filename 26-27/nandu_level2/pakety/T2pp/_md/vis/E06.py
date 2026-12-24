"""Рисунки главы 6. DG ∥ EF; DN = 3, EF = NG = 5 (3EF = 5DN); D = (0, 0), y вверх; прямых углов нет."""
import os
from ris import *
H = 3.6
PT = {'D': (0, 0), 'E': (.8, H), 'F': (5.8, H), 'G': (8, 0), 'N': (3, 0)}
f = Ris(PT, ['DE', 'EF', 'FG', 'GD', 'EN', 'FN'], U=9, mw=440, off={'E': (-1, -2.4), 'F': (1, -2.4)})
TC = {'DEN': GREEN, 'EFN': RED, 'NFG': BLUE}
t = lambda n, op=.42: f.poly(n, TC[n], op)
c = lambda n: cv({**TC, 'EFG': VIO}[n], n)
def efg(op=.42):                                    # EFG: стороны EF и FG сплошные, EG не проведена — пунктир
    return f.poly('EFG', VIO, op, 0) + f.line('E', 'F', VIO, 1) + f.line('F', 'G', VIO, 1) + f.line('E', 'G', VIO, .9, True)
V = {}
V['в) Чему равна площадь EFG?'] = f.uslovie()
V['разрезают чертёж на три треугольника DEN, EFN и NFG'] = f.risunok(''.join(map(t, TC)), f"{c('DEN')}, {c('EFN')}, {c('NFG')}")
V['EFN — один из трёх треугольников'] = f.risunok(t('EFN', .5), f"а) площадь {c('EFN')}")
V['DEFG состоит из DEN, EFN и NFG'] = f.risunok(''.join(t(n, .5) for n in TC), f"б) {c('DEN')} + {c('EFN')} + {c('NFG')}")
V['сторона EF у него общая с EFN'] = f.risunok(efg(.5), f"в) площадь {c('EFG')}; пунктир — сторона EG")

s = ''.join(map(t, TC)) + efg(.18) + f.txt((4, 2.95), 'EFG ③', 0, 1, LAB) + f.txt((1.27, 1.1), '36', 0, 1, LAB, 3.6) + f.txt((3.1, 1.5), '? ①', 0, 1, LAB) + f.txt((5.2, .5), '? ②', 0, 1, LAB)
V['S(DEN) = 36 → S(EFN) → S(NFG) и S(EFG)'] = f.risunok(s, f"Площадь {c('DEN')} известна; номер — раздел, где найдём площадь: ① {c('EFN')}, ② {c('NFG')}, ③ {c('EFG')} (пунктир — его сторона EG).")

def vys(p, niz):                                    # перпендикуляр из вершины p на другую параллельную прямую
    x, y = PT[p]; q = (x, 0 if niz else H)
    return f.line(p, q, LAB, .7, True) + f.pryamoy(q, p, (x + 1, q[1]), LAB) + f.txt((x, H / 2), 'h', 2, 1, LAB)
s = t('DEN') + t('EFN') + vys('E', True) + vys('N', False) + f.met('D', 'N', '3 части', 'n', GREEN) + f.met('E', 'F', '5 частей', 'v', RED)
V['у DEN и EFN высота одна: h'] = f.risunok(s, f"У {c('DEN')} и {c('EFN')} высоты отмечены белым пунктиром. Найди прямоугольник, у которого они будут противоположными сторонами.")
s = t('EFN') + t('NFG') + vys('N', False) + vys('F', True) + f.zas((2.05, H), col=LAB) + f.zas((4.25, 0), col=LAB)
V['у NFG и EFN высота одна: h'] = f.risunok(s, f"{c('EFN')} и {c('NFG')}: засечки — равные основания EF и NG, пунктир h — расстояние между параллельными DG и EF.")
s = (t('EFN') + efg() + f.line('F', (8, H), MUT, .5, True) + vys('N', False) + f.line('G', (8, H), LAB, .7, True) +
     f.pryamoy((8, H), 'G', (7, H), LAB) + f.txt((8, H / 2), 'h', 2, 1, LAB) + f.line('E', 'F', GOLD, 1.6))
V['у EFG и EFN основание EF общее'] = f.risunok(s, f"{c('EFG')} и {c('EFN')}: общее основание {cv(GOLD, 'EF')}, пунктир h — расстояние между параллельными DG и EF.")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp_glava_06.vis.json'))
