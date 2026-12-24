"""Рисунки главы 2. Координаты — в кирпичах x (сторона квадратной детали), P = (0, 0), y вверх; 10 × 6."""
import os
from ris import *
# левая половина верхних трёх рядов: (ширина, закрашена); последняя деталь ряда — на средней линии
RYADY = [[(2, 1), (1, 0), (1, 0), (2, 1)],
         [(1, 0), (2, 1), (1, 0), (2, 0)],
         [(2, 0), (1, 1), (1, 1), (2, 0)]]
DET = []                                   # (x, y, ширина, закрашена), (x, y) — левый нижний угол
for j, r in enumerate(RYADY + RYADY[::-1]):
    x = 0
    for w, z in r + r[-2::-1]:
        DET.append((x, 5 - j, w, z)); x += w
PT = {'P': (0, 0), 'U': (10, 0), 'W': (10, 6), 'Z': (0, 6)}
SEG = ['PU', 'UW', 'WZ', 'ZP'] + [((0, j), (10, j)) for j in range(1, 6)]
SEG += [((x, y), (x, y + 1)) for x, y, w, z in DET if x]
f = Ris(PT, SEG, U=9, pole=11, mw=500)
ug = lambda d: [(d[0], d[1]), (d[0] + d[2], d[1]), (d[0] + d[2], d[1] + 1), (d[0], d[1] + 1)]
fill = lambda t, col, op=.35, w=.5: ''.join(f.poly(ug(d), col, op, w) for d in t)
Z1 = [d for d in DET if d[3]]
Z0 = [d for d in DET if not d[3]]
ser = fill(Z1, MUT, .22, 0)                # закрашенная часть условия — тускло на рисунках решения
V = {}
V['в) Сколько таких же прямоугольных деталей нужно, чтобы покрыть всю незакрашенную часть без дыр и наложений?'] = \
    f.uslovie(fill(Z1, MUT, .55, 0))
xm = f.line((2, 6), (3, 6), GOLD, 1.6) + f.met((2, 6), (3, 6), 'x', 'v')      # исходное место x
dl = lambda col: f.met('P', 'U', '10x', 'n', col) + f.met('P', 'Z', '6x', 'l', col)
kont = lambda col: f.poly('PUWZ', col, 0, 1.4)
s = xm + f.line((4, 6), (6, 6), GOLD, 1.6) + f.met((4, 6), (6, 6), '2x', 'v')
s += f.line('P', 'U', GOLD, 1.3) + f.line('P', 'Z', GOLD, 1.3) + dl(GOLD)
V['ZW = PU = 10x, PZ = UW = 6x.'] = f.risunok(s, f"{cv(GOLD, 'x')} — сторона квадратной детали", fon=ser)
V['в периметре PUWZ две стороны по 10x и две стороны по 6x.'] = f.risunok(
    kont(BLUE) + dl(BLUE) + xm, f"а) {cv(BLUE, 'периметр PUWZ')}", fon=ser)
V['это весь PUWZ минус закрашенная часть; площадь закрашенной части дана.'] = f.risunok(
    fill(Z0, VIO, .35) + dl(GOLD) + xm, f"б) {cv(VIO, 'площадь незакрашенной части')}: 10x · 6x − 700", fon=ser)
odna = (4, 3, 2, 0)
assert odna in Z0
V['их площади в сумме дают площадь незакрашенной части.'] = f.risunok(
    fill([d for d in Z0 if d != odna], VIO, .3) + fill([odna], GOLD, .6, 1) + xm,
    f"в) сколько {cv(GOLD, 'прямоугольных деталей')} покроют {cv(VIO, 'незакрашенную часть')}", fon=ser)
P2, K1 = [d for d in Z1 if d[2] == 2], [d for d in Z1 if d[2] == 1]
s = fill(P2, BLUE, .45) + fill(K1, GREEN, .45)
s += f.line((5, -.5), (5, 6.5), RED, .7, True) + f.line((-.5, 3), (10.5, 3), RED, .7, True)
for n, p in {1: (1, 5.5), 2: (2, 4.5), 3: (2.5, 3.5), 4: (3.5, 3.5), 5: (4.5, 5.5), 6: (4.5, .5)}.items():
    s += f.txt(p, str(n), 0, 1.4, INK, 4)
V['Отметим пунктиром границы четвертей и пронумеруем несколько закрашенных деталей.'] = f.risunok(
    s, f"закрашены {cv(BLUE, 'прямоугольные детали')} и {cv(GREEN, 'квадратные детали')}, {cv(RED, 'средние линии')} делят PUWZ на четверти")
s = fill([(0, 5, 2, 1)], BLUE, .5, 1) + fill([(2, 3, 1, 1)], GREEN, .5, 1)
s += f.met((0, 6), (2, 6), '2x', 'v', BLUE) + f.met((0, 5), (0, 6), 'x', 'l', BLUE)
s += f.met((2, 3), (3, 3), 'x', 'n', GREEN) + f.met((2, 3), (2, 4), 'x', 'l', GREEN)
V['S(квадратной детали) = x · x = x²'] = f.risunok(
    s, f"{cv(BLUE, 'прямоугольная деталь')} 2x × x, {cv(GREEN, 'квадратная деталь')} x × x", fon=ser)
# покрытие незакрашенной части 16 прямоугольными деталями: (x, y, ширина, высота)
POK = [(0, 3, 1, 2), (0, 1, 1, 2), (1, 2, 1, 2), (2, 5, 2, 1), (3, 4, 2, 1), (2, 0, 2, 1), (3, 1, 2, 1)]
POK += [(10 - x - w, y, w, h) for x, y, w, h in POK] + [(4, 3, 2, 1), (4, 2, 2, 1)]
s = ''.join(f.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], VIO, .35, 1.1) for x, y, w, h in POK)
V['остальные детали можно положить горизонтально.'] = f.risunok(
    s, f"в) {cv(VIO, '16 прямоугольных деталей')} покрывают незакрашенную часть, у левого и правого края они стоят вертикально", fon=ser)
if __name__ == '__main__':
    zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_02.vis.json'))
