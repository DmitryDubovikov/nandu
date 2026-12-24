"""Рисунки главы 8. Координаты — в сантиметрах, y вверх. Пример 1: x = 4, h = 11; пример 2: x = 9, h = 5."""
import os
from ris import *
V = {}


def razmer_v(f, a, b, s, dx, col):
    """Размерная линия вертикального отрезка ab, вынесенная на dx единиц SVG: dx > 0 — вправо, dx < 0 — влево."""
    (x, y1), (_, y2) = f.xy(a), f.xy(b)
    X, z = r2(x + dx), 1 if dx > 0 else -1
    ln = lambda p, q, r, t: f"<line x1='{r2(p)}' y1='{q}' x2='{r2(r)}' y2='{t}' stroke='{col}' stroke-width='0.5'/>"
    return ln(X, y1, X, y2) + ln(X - 1, y1, X + 1, y1) + ln(X - 1, y2, X + 1, y2) + (
        f"<text x='{r2(X + z * (2 + len(s) * .9))}' y='{r2((y1 + y2) / 2 + 1.1)}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>")


# ---------- пример 1: шесть квадратов 4 × 4 над тремя деталями 8 × 11
PT = {'P': (0, 0), 'N': (0, 11), 'G': (0, 15), 'E': (4, 11), 'W': (24, 15), 'Z': (24, 11), 'T': (24, 0)}
SEG = ['PG', 'GW', 'WT', 'TP', 'NZ', 'ET'] + [((4 * i, 11), (4 * i, 15)) for i in range(1, 6)] + [((8 * i, 0), (8 * i, 11)) for i in (1, 2)]
f = Ris(PT, SEG, U=3.4, pole=13, mw=420, off={'E': (2.6, -1.6)})
V['б) Чему равна площадь PNET?'] = f.uslovie()
xm = f.line('N', 'G', GOLD, 1.6) + f.met('N', 'G', 'x', 'l')
hm = lambda c=GREEN, s='h': f.line('P', 'N', c, 1.4) + f.met('P', 'N', s, 'l', c)
niz = lambda s, c: f.razmer('P', 'T', s, 7.5, c)
verh = lambda s, c: f.razmer('G', 'W', s, -7.5, c)

s = ''.join(f.line((4 * i, 11), (4 * i + 4, 11), GOLD, 1.5) + f.zas((4 * i, 11)) + f.txt((4 * i + 2, 11), 'x', 2.5 if i == 1 else 0, -1.6) for i in range(6)) + f.zas((24, 11))
s += ''.join(f.txt((8 * i + 4, 11), '2x', 0, 4.6) for i in range(3))
V['вдоль NZ равна двум сторонам квадрата ⇒ берём кирпич x = сторона квадрата.'] = f.risunok(
    s, f"Вдоль NZ сверху шесть {cv(GOLD, 'x')}, снизу три детали: по {cv(GOLD, '2x')} на каждую.")
s = xm + hm()
V['x = NG, h = PN.'] = f.risunok(s, f"Неизвестных длин две: {cv(GOLD, 'x')} и {cv(GREEN, 'h')}.")
s = f.poly('PGWT', GREEN, .16, 1.2) + f.poly('NGWZ', BLUE, .4, 1.2) + xm + hm()
V['одна неизвестная длина только у периметра NGWZ ⇒ начинаем с периметра NGWZ.'] = f.risunok(
    s, f"В {cv(BLUE, 'NGWZ')} только x, в {cv(GREEN, 'PGWT')} x и h.")
D = [(0, 0), (0, 11), (8, 11), (8, 0)]
s = f.poly(D, VIO, .4, 1.2) + xm + f.met('P', 'N', 'h', 'l', VIO) + f.met((0, 0), (8, 0), '2x', 'n', VIO)
V['у детали две стороны 2x и две стороны h.'] = f.risunok(s, f"а) периметр одной {cv(VIO, 'прямоугольной детали')}")
s = f.poly('PNET', RED, .35, 1.2) + xm + f.met('P', 'N', 'h', 'l', RED) + f.met('N', 'E', 'x', 'v', RED) + niz('6x', RED) + f.pryamoy('P', 'N', 'T')
V['Основания NE = x и PT = 6x, высота PN = h.'] = f.risunok(s, f"б) площадь {cv(RED, 'PNET')}", niz=2)
s = f.poly('NGWZ', BLUE, .4, 1.2) + xm + verh('6x', BLUE)
V['у NGWZ две стороны GW = 6x и две стороны NG = x.'] = f.risunok(s, f"периметр {cv(BLUE, 'NGWZ')} равен 56 см", verh=1)
s = f.poly('PGWT', GREEN, .3, 1.2) + f.line('N', 'G', GOLD, 1.6) + f.met('N', 'G', '4', 'l') + hm() + niz('24', GREEN)
V['у PGWT стороны PT = 6x = 24 и PG = h + x = h + 4.'] = f.risunok(s, f"площадь {cv(GREEN, 'PGWT')} равна 360 см²", niz=2)

# ---------- пример 2: 15 деталей 9 × 5, FLRU — три средние детали среднего ряда
PT = {'B': (0, 15), 'J': (45, 15), 'V': (45, 0), 'S': (0, 0), 'F': (9, 10), 'L': (36, 10), 'R': (36, 5), 'U': (9, 5)}
SEG = ['BJ', 'JV', 'VS', 'SB'] + [((0, y), (45, y)) for y in (5, 10)] + [((9 * i, 0), (9 * i, 15)) for i in range(1, 5)]
g = Ris(PT, SEG, U=2.3, pole=15, mw=535, off={'F': (-2.6, -1.6), 'L': (2.6, -1.6), 'R': (2.6, 4), 'U': (-2.6, 4)})
V['б) Чему равна площадь BJVS?'] = g.uslovie(g.poly('FLRU', MUT, .4, .3))
xm = g.line('F', (18, 10), GOLD, 1.6) + g.met('F', (18, 10), 'x', 'v')
hm = lambda c=GREEN: g.line('F', 'U', c, 1.6) + g.met('F', 'U', 'h', 'l', c)
niz = lambda c: g.razmer('S', 'V', '5x', 7.5, c)
lev = lambda c: razmer_v(g, 'B', 'S', '3h', -6.5, c)
V['x — сторона детали вдоль FL, h = FU.'] = g.risunok(xm + hm(), f"Букв две: {cv(GOLD, 'x')} и {cv(GREEN, 'h')}.")
s = g.poly('BJVS', BLUE, .25, 1.3) + xm + hm() + niz(BLUE) + lev(BLUE)
V['⇒ две стороны BJ = 5x и две стороны BS = 3h.'] = g.risunok(s, f"периметр {cv(BLUE, 'BJVS')} равен 120 см", niz=2)
s = g.poly('FLRU', RED, .35, 1.3) + xm + g.met('F', 'U', 'h', 'l', RED) + g.txt((22.5, 5), '3x', 0, 4.4, RED)
V['⇒ две стороны FL = 3x и две стороны FU = h.'] = g.risunok(s, f"периметр {cv(RED, 'FLRU')} равен 64 см")
s = g.poly([(0, 5), (0, 10), (45, 10), (45, 5)], VIO, .35, 1.3) + xm + hm(VIO) + niz(VIO)
V['средний ряд — прямоугольник со сторонами 5x и h.'] = g.risunok(s, f"а) периметр {cv(VIO, 'среднего ряда')}", niz=2)
s = g.poly('BJVS', BLUE, .3, 1.3) + xm + hm() + niz(BLUE) + lev(BLUE)
V['BJVS — прямоугольник со сторонами BJ = 5x и BS = 3h.'] = g.risunok(s, f"б) площадь {cv(BLUE, 'BJVS')}", niz=2)
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_08.vis.json'))
