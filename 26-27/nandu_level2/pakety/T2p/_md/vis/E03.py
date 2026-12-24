"""Рисунки главы 3. Координаты — в кирпичах x = GH: AB = 6, BC = 5, BK = 2, KL = 3; A = (0, 0), y вверх.
AE = 0,6 и DH = 4,4 в условии не даны: для чертежа взяты любые, ответы от них не зависят."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (6, 0), 'C': (6, 5), 'D': (0, 5), 'E': (.6, 0), 'F': (3.6, 0), 'G': (5.4, 5), 'H': (4.4, 5),
      'K': (8, 0), 'L': (8, 3)}
f = Ris(PT, ['AK', 'BC', 'CD', 'DA', 'EH', 'FG', 'KL', 'LC'], U=8.25, mw=400,
        off={'B': (0, 4.4), 'C': (2.6, -1.6), 'L': (3.2, 0)})
V = {}
V['б) Чему равна площадь EFGH?'] = f.uslovie(mw=380)

xm = f.line('H', 'G', GOLD, 1.6) + f.txt((4.9, 5), 'x', 0, -2)      # исходное место x — GH
s = xm + f.met('E', 'F', '3x', 'n') + f.met('B', 'K', '2x', 'n') + f.met('K', 'L', '3x', 'p')
s += f.met('A', 'D', '5x', 'l') + f.met('B', 'C', '5x', 'p', t=.4) + f.razmer('A', 'B', '6x', 9)
V['x = GH, AB = 6x, BC = AD = 5x, EF = KL = 3x, BK = 2x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = GH", niz=6)

# рамка: основания — толстые, цвет фигуры; высота — красная
s = f.poly('BKLC', BLUE, .25, 0) + f.line('A', 'K', INK, .7) + f.line('B', 'C', BLUE, 1.6) + f.line('K', 'L', BLUE, 1.6)
s += f.line('B', 'K', RED, 1.4) + f.pryamoy('B', 'K', 'C') + f.pryamoy('K', 'B', 'L') + xm
V['BKLC — трапеция, BC и KL — основания, BK — высота.'] = f.risunok(
    s, f"{cv(BLUE, 'BC и KL')} перпендикулярны прямой AK, {cv(RED, 'BK')} — высота")
s = f.poly('EFGH', VIO, .25, 0) + f.line('A', 'B', INK, .7) + f.line('D', 'C', INK, .7)
s += f.line('E', 'F', VIO, 1.6) + f.line('A', 'D', RED, 1.4) + f.pryamoy('A', 'D', 'B') + f.pryamoy('D', 'A', 'C') + xm
V['EF и GH — основания, высота равна AD.'] = f.risunok(
    s, f"{cv(VIO, 'EF')} и {cv(GOLD, 'GH')} лежат на AB и CD, {cv(RED, 'AD')} — высота")

# почему формула верна: диагональ режет трапецию на два треугольника с высотой h
g = Ris({'1': (0, 0), '2': (5, 0), '3': (3.7, 3), '4': (1.5, 3)}, [], U=8.25)
s = g.poly('123', BLUE, .35) + g.poly('134', GREEN, .35)
s += g.met('1', '2', 'a', 'n', BLUE) + g.met('4', '3', 'b', 'v', GREEN) + g.line((0, 3), '4', MUT, .5, True)
for v, n, r in (((3.7, 0), '3', '2'), ((0, 3), '1', '4')):
    s += g.line(v, n, RED, .7, True) + g.pryamoy(v, r, n, RED)
s += g.txt((3.7, 1.3), 'h', -2.4, 0, RED) + g.txt((0, 1.5), 'h', -2.6, 1, RED)
V['с основаниями a и b и высотами одной длины h.'] = figure(
    g.svg(s, 'Диагональ режет трапецию на два треугольника', mw=300), f"треугольники с основаниями {cv(BLUE, 'a')} и {cv(GREEN, 'b')}, высота у обоих {cv(RED, 'h')}")

s = f.poly('BKLC', BLUE, .4) + f.met('B', 'C', '5x', 'l', BLUE, t=.4) + f.met('K', 'L', '3x', 'p', BLUE) + f.met('B', 'K', '2x', 'n', BLUE) + xm
V['с основаниями BC = 5x и KL = 3x и высотой BK = 2x.'] = f.risunok(s, f"а) площадь {cv(BLUE, 'BKLC')}")
s = f.poly('EFGH', VIO, .4) + f.met('E', 'F', '3x', 'n', VIO) + f.line('A', 'D', RED, 1.2) + f.met('A', 'D', '5x', 'l', RED) + xm
V['с основаниями EF = 3x и GH = x и высотой AD = 5x.'] = f.risunok(s, f"б) площадь {cv(VIO, 'EFGH')}")
s = f.poly('ABCD', GREEN, 0, 1.2) + f.razmer('A', 'B', '6x', 8, GREEN) + f.met('B', 'C', '5x', 'p', GREEN, t=.4) + xm
V['ABCD — прямоугольник со сторонами AB = 6x и BC = 5x.'] = f.risunok(s, f"периметр {cv(GREEN, 'ABCD')} равен 132 см", niz=5)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_03.vis.json'))
