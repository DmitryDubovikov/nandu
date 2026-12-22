"""Рисунки главы 10. Пример 1 — координаты в кирпичах x = FJ; пример 2 — в сантиметрах (x = 11, ширина рамки 3). y вверх."""
import os
from ris import *
V = {}


def ramka(f, vnesh, vnutr, col, op=.4):
    """Закраска части между внешней и внутренней фигурой, оба контура обведены."""
    d = ' '.join('M' + ' L'.join('%s,%s' % f.xy(p) for p in k) + ' Z' for k in (vnesh, vnutr))
    return f"<path d='{d}' fill='{col}' fill-opacity='{op}' fill-rule='evenodd' stroke='{col}' stroke-width='1.1' stroke-linejoin='round'/>"


# ---------- пример 1: BDRZ 5 × 4, EHNU 3 × 3, FJPT 1 × 1; края рамок все разной ширины
PT = {'B': (0, 4), 'D': (5, 4), 'R': (5, 0), 'Z': (0, 0),
      'E': (.8, 3.45), 'H': (3.8, 3.45), 'N': (3.8, .45), 'U': (.8, .45),
      'F': (2.25, 2.85), 'J': (3.25, 2.85), 'P': (3.25, 1.85), 'T': (2.25, 1.85)}
SEG = ['BD', 'DR', 'RZ', 'ZB', 'EH', 'HN', 'NU', 'UE', 'FJ', 'JP', 'PT', 'TF']
L, R_ = -2.8, 2.8
f = Ris(PT, SEG, U=22, pole=12, mw=440, off={'E': (L, -1.4), 'H': (R_, -1.4), 'N': (R_, 4), 'U': (L, 4),
                                           'F': (L, -1.2), 'J': (R_, -1.2), 'P': (R_, 4), 'T': (L, 4)})
V['б) Чему равен периметр EHNU?'] = f.uslovie(ramka(f, 'BDRZ', 'EHNU', MUT, .4) + f.poly('FJPT', MUT, .4, .3))
xm = f.line('F', 'J', GOLD, 1.7) + f.met('F', 'J', 'x', 'v')
eh = lambda c: f.line('E', 'H', c, 1.4) + f.met('E', 'H', '3x', 'n', c, t=.25)
bd = lambda c: f.line('B', 'D', c, 1.4) + f.met('B', 'D', '5x', 'v', c)
dr = lambda c: f.line('D', 'R', c, 1.4) + f.met('D', 'R', '4x', 'p', c)
V['FJ = x, EH = 3x, DR = 4x, BD = 5x.'] = f.risunok(xm + eh(BLUE) + bd(GREEN) + dr(GREEN), f"Все данные стороны измерены кирпичом {cv(GOLD, 'x')}.")
V['незакрашенная рамка — это квадрат EHNU, из которого вырезан квадрат FJPT.'] = f.risunok(
    ramka(f, 'EHNU', 'FJPT', BLUE) + xm + eh(BLUE), f"а) площадь {cv(BLUE, 'незакрашенной рамки')}")
V['у квадрата EHNU четыре стороны по 3x.'] = f.risunok(
    f.poly('EHNU', VIO, .12, 1.7) + xm + eh(VIO), f"б) периметр {cv(VIO, 'EHNU')}")
V['закрасим их разными цветами.'] = f.risunok(
    ramka(f, 'BDRZ', 'EHNU', GREEN) + f.poly('FJPT', RED, .5, 1.1) + bd(GREEN) + dr(GREEN) + eh(GREEN) + f.met('F', 'J', 'x', 'v'),
    f"{cv(RED, 'квадрат FJPT')} и {cv(GREEN, 'закрашенная рамка')} вместе: 300 см²")

# ---------- пример 2: GLSW 17 × 17, KMQV 11 × 11, ширина рамки 3
PT = {'G': (0, 17), 'L': (17, 17), 'S': (17, 0), 'W': (0, 0), 'K': (3, 14), 'M': (14, 14), 'Q': (14, 3), 'V': (3, 3)}
SEG = ['GL', 'LS', 'SW', 'WG', 'KM', 'MQ', 'QV', 'VK']
g = Ris(PT, SEG, U=5.6, pole=13, mw=400, off={'K': (3, 4.6), 'M': (-3, 4.6), 'Q': (-3, -2.4), 'V': (3, -2.4)})
V['в) Чему равна площадь четырёхугольника GLMK?'] = g.uslovie(ramka(g, 'GLSW', 'KMQV', MUT, .4))
xm = g.line('K', 'M', GOLD, 1.7) + g.met('K', 'M', 'x', 'n')
V['x = KM, сторона внутреннего квадрата.'] = g.risunok(xm, f"Неизвестная длина одна: {cv(GOLD, 'x')}.")
V['KMQV — квадрат со стороной x.'] = g.risunok(g.poly('KMQV', VIO, .35, 1.2) + xm, f"а) площадь {cv(VIO, 'KMQV')}")
k = 17 / 2
shir = lambda x0: g.line((x0, k), (x0 + 3, k), RED, 1.1) + g.txt((x0 + 1.5, k), '3', 0, -1.6, RED)
V['GL = 3 + x + 3 = x + 6'] = g.risunok(
    g.poly('GLSW', BLUE, .1, 1.7) + shir(0) + shir(14) + g.line((3, k), (14, k), GOLD, 1.1) + g.txt((k, k), 'x', 0, -1.6) +
    g.razmer('W', 'S', 'x + 6', 5.5, BLUE), f"б) периметр {cv(BLUE, 'GLSW')}", niz=1)
C = (BLUE, GREEN, RED, VIO)
tr = ['GLMK', 'LSQM', 'SWVQ', 'WGKV']
V['трапеции GLMK, LSQM, SWVQ и WGKV одинаковые.'] = g.risunok(
    ''.join(g.poly(t, c, .4, 1) for t, c in zip(tr, C)), f"в) площадь {cv(BLUE, 'GLMK')}: одна из четырёх одинаковых трапеций")
s = (g.poly([(3, 14), (3, 17), (14, 17), (14, 14)], BLUE, .4, 1) + g.poly([(0, 17), (3, 17), (3, 14)], GREEN, .45, 1) +
     g.poly([(14, 17), (17, 17), (14, 14)], GREEN, .45, 1) + xm + g.txt((3, 15.5), '3', 2.6, 1.1, BLUE) +
     g.met((0, 17), (3, 17), '3', 'v', GREEN) + g.met((14, 17), (17, 17), '3', 'v', GREEN))
V['В углу рамки стоит квадрат 3 × 3, отрезок KG делит его пополам.'] = g.risunok(
    s, f"{cv(BLUE, 'прямоугольник 3 × x')} и два {cv(GREEN, 'треугольника')} с катетами 3")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp_glava_10.vis.json'))
