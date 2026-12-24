"""Рисунки главы 5. Координаты — в сантиметрах: AB = 14, AD = 12, AE = 5, x = 2; A = (0, 0), y вверх."""
import os
from ris import *
PT = {'A': (0, 0), 'B': (14, 0), 'C': (14, 12), 'D': (0, 12), 'E': (5, 0), 'F': (19, 0)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DA', 'BF', 'DE', 'CE', 'CF'], U=4, mw=400,
        off={'B': (0, 4.4), 'E': (0, 4.4), 'C': (0, -2.2)})
V = {}
V['б) Чему равен периметр EBC?'] = f.uslovie(mw=380)

xm = f.line('A', (2, 0), GOLD, 1.6) + f.txt((1, 0), 'x', 0, 4.4)      # исходное место x — у A
s = xm + ''.join(f.zas((i, 0)) for i in range(2, 14, 2))
s += f.razmer('A', 'B', '7x', 8) + f.met('D', 'C', '7x', 'v') + f.met('A', 'D', '6x', 'l') + f.met('B', 'C', '6x', 'p', t=.3)
V['x = AB : 7, на стороне AB семь кирпичей.'] = f.risunok(s, niz=5)

s = f.poly('DEFC', BLUE, .12, 0) + f.line('E', 'F', BLUE) + f.line('C', 'D', BLUE) + f.line('D', 'E', RED, 1.3) + f.line('C', 'F', RED, 1.3) + xm
V['EF идёт по прямой AB, а DE и CF наклонные.'] = f.risunok(s, f"а) периметр DEFC: наклонные {cv(RED, 'DE')} и {cv(RED, 'CF')}")
s = f.poly('EBC', BLUE, .12, 0) + f.line('E', 'B', BLUE) + f.line('B', 'C', BLUE) + f.line('C', 'E', GREEN, 1.3) + xm
V['EB и BC идут по сторонам прямоугольника ABCD, а CE наклонная.'] = f.risunok(s, f"б) периметр EBC: наклонная {cv(GREEN, 'CE')}")

# сдвиг DE вправо на CD: два промежуточных положения пунктиром, стрелка сдвига над CD
X1, Y = f.xy((0, 12)); X2, _ = f.xy((14, 12)); Y -= 8
strelka = (f"<line x1='{X1}' y1='{Y}' x2='{X2 - 1.5}' y2='{Y}' stroke='{BLUE}' stroke-width='0.6'/>"
           f"<path d='M{X2 - 2.2},{Y - 1.3} L{X2},{Y} L{X2 - 2.2},{Y + 1.3} Z' fill='{BLUE}'/>"
           + f.txt((7, 12), 'сдвиг на CD', 0, -9.8, BLUE))
s = f.poly('DEFC', RED, .08, 0) + ''.join(f.line((d, 12), (5 + d, 0), RED, .5, True) for d in (14 / 3, 28 / 3))
s += f.line('D', 'C', BLUE) + f.line('E', 'F', BLUE) + f.line('D', 'E', RED, 1.3) + f.line('C', 'F', RED, 1.3) + strelka
V['пересекаются в единственной точке F ⇒ точка E придёт в точку F.'] = f.risunok(s, f"{cv(RED, 'DE')} сдвигаем вправо, пока D не придёт в C", verh=6)
s = f.poly('CDE', VIO, .2, 0) + f.poly('AED', GOLD, .2, 0) + f.line('C', 'E', GREEN, 1.3) + f.line('D', 'E', RED, 1.3)
s += f.txt((1.8, 4), '30', 0, 0, GOLD) + f.txt((6.3, 8.5), '42', 0, 0, VIO)
V['сначала найдём DE из периметра AED, потом CE из периметра CDE.'] = f.risunok(
    s, f"{cv(RED, 'DE')} входит в периметры {cv(GOLD, 'AED')} и {cv(VIO, 'CDE')}, {cv(GREEN, 'CE')} — только в периметр {cv(VIO, 'CDE')}")

s = ''.join(f.line(*p, GOLD, 1.3) for p in ('AB', 'BC', 'CD', 'DA'))
s += f.razmer('A', 'B', '7x', 8) + f.met('D', 'C', '7x', 'v') + f.met('A', 'D', '6x', 'l') + f.met('B', 'C', '6x', 'p', t=.3)
V['Подставим AB = 7x и BC = 6x в уравнение.'] = f.risunok(s, f"периметр {cv(GOLD, 'ABCD')} равен 52 см", niz=5)
s = f.poly('AED', GOLD, .25) + f.line('D', 'E', RED, 1.3) + f.txt((2.5, 0), '5', 0, 4.4) + f.met('A', 'D', '12', 'l') + f.txt((2.5, 6), 'DE = ?', 8.6, -1, RED)
V['Подставим AE = 5 и AD = 6x = 12 в уравнение.'] = f.risunok(s, f"периметр {cv(GOLD, 'AED')} равен 30 см")
s = f.poly('CDE', VIO, .25) + f.line('D', 'E', RED, 1.3) + f.line('C', 'E', GREEN, 1.3) + f.met('D', 'C', '14', 'v', VIO) + f.txt((2.5, 6), '13', -3.6, 2.5, RED) + f.txt((9.5, 6), 'CE = ?', -7.5, -1.6, GREEN)
V['Подставим CD = 7x = 14 и DE = 13 в уравнение.'] = f.risunok(s, f"периметр {cv(VIO, 'CDE')} равен 42 см")
s = f.poly('DEFC', BLUE, .1, 0) + f.line('E', 'F', BLUE) + f.line('B', 'C', BLUE) + f.line('C', 'D', BLUE) + f.line('D', 'E', RED, 1.3) + f.line('C', 'F', RED, 1.3) + f.line('C', 'E', GREEN, 1.3)
s += f.txt((2.5, 0), '5', 0, 4.4) + f.txt((9.5, 0), '9', 0, 4.4, BLUE) + f.razmer('E', 'F', '14', 8, BLUE) + f.met('D', 'C', '14', 'v', BLUE) + f.txt((2.5, 6), '13', -3.6, 2.5, RED)
s += f.txt((14, 4), '12', -3, 1, BLUE) + f.txt((16.5, 6), '13', 4, 0, RED) + f.txt((9.5, 6), '15', -3.6, -1, GREEN)
V['EB = AB − AE = 14 − 5 = 9'] = f.risunok(s, 'все длины в сантиметрах', niz=5)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2_glava_05.vis.json'))
