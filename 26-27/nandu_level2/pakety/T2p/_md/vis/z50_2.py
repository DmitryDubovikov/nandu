"""Рисунки задачи T2p-50-2. Координаты в см: R = (0, 0), сторона PR вертикальна, основание QR наклонно, y вверх."""
import os
from ris import *
PT = {'P': (0, 52), 'Q': (-480 / 13, 200 / 13), 'R': (0, 0), 'F': (26, 0), 'E': (26, 52), 'T': (-240 / 13, 100 / 13)}
f = Ris(PT, ['PQ', 'QR', 'PR', 'PT', 'RF', 'FE', 'PE', 'RE'], U=1.25, mw=380, off={'T': (-2, 4.4), 'R': (-1.5, 4.6)})
ROZ = '#f78fc4'      # PQR — розовый; PQT — синий; PTR — зелёный; PRE — фиолетовый; PRFE — красный; PQRFE — синий
V = {}


def normal(a, b):
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return (x1 + x2) / 2, (y1 + y2) / 2, (x2 - x1) / d, (y2 - y1) / d


def dl(a, b, s, col, k=3.4):
    """Длина у середины наклонного отрезка ab, на k единиц влево по ходу от a к b (на экране)."""
    X, Y, ux, uy = normal(a, b)
    return (f"<text x='{r2(X + uy * k)}' y='{r2(Y - ux * k + 1.1)}' fill='{col}' font-size='3.2' "
            f"text-anchor='middle' font-weight='600'>{s}</text>")


def ravny(a, b, n, col=LAB):
    """n чёрточек поперёк середины отрезка ab: знак равных отрезков."""
    X, Y, ux, uy = normal(a, b)
    out = ''
    for i in range(n):
        k = (i - (n - 1) / 2) * 1.3
        x, y = X + ux * k, Y + uy * k
        out += (f"<line x1='{r2(x - uy * 1.6)}' y1='{r2(y + ux * 1.6)}' x2='{r2(x + uy * 1.6)}' y2='{r2(y - ux * 1.6)}' "
                f"stroke='{col}' stroke-width='0.6' stroke-linecap='round'/>")
    return out


xm = f.line('R', 'F', GOLD, 1.6) + f.met('R', 'F', 'x', 'n', GOLD)          # x всегда у стороны RF
xm26 = f.line('R', 'F', GOLD, 1.6) + f.met('R', 'F', 'x = 26', 'n', GOLD)
ugol = lambda v, a, b: f.pryamoy(v, a, b, INK, 2)
V['в) Чему равна площадь PTRE?'] = f.uslovie(mw=360)

s = f.poly('PRFE', RED, .12) + xm + dl('P', 'E', 'x', RED) + dl('E', 'F', '2x', RED) + dl('R', 'P', '2x', RED)
V['x = RF, стороны прямоугольника PRFE равны 2x и x.'] = f.risunok(s, f"{cv(GOLD, 'x')} = RF")

s = f.poly('PQT', BLUE, .4) + f.poly('PTR', GREEN, .4) + f.line('P', 'T', GOLD, 1.3)
s += ravny('P', 'Q', 1) + ravny('P', 'R', 1) + ravny('Q', 'T', 2) + ravny('T', 'R', 2) + ugol('T', 'P', 'Q') + ugol('T', 'P', 'R') + xm
V['при сгибе по PT треугольник PQT ложится на PRT.'] = f.risunok(
    s, f"{cv(GOLD, 'PT')} — линия сгиба; {cv(BLUE, 'PQT')} ложится на {cv(GREEN, 'PRT')}")

s = f.poly('PQR', ROZ, 0, 1.3) + dl('R', 'P', '2x', ROZ) + xm
V['в периметр PQR входят PQ, QR и PR = 2x.'] = f.risunok(s, f"а) периметр {cv(ROZ, 'PQR')}")
s = f.poly('PQR', ROZ, .4) + f.line('P', 'T', INK, 1.3) + ugol('T', 'P', 'R') + xm
V['у треугольника PQR основание QR и высота PT.'] = f.risunok(s, f"б) площадь {cv(ROZ, 'PQR')}, высота PT")
s = f.poly('PTR', GREEN, .4) + f.poly('PRE', VIO, .4) + ugol('T', 'P', 'R') + ugol('P', 'R', 'E')
s += dl('P', 'E', 'x', VIO) + xm
V['режет PTRE на два прямоугольных треугольника'] = f.risunok(
    s, f"в) площадь PTRE: {cv(GREEN, 'PTR')} и {cv(VIO, 'PRE')}")

s = f.line('P', 'Q', ROZ, 1.5) + f.line('P', 'R', ROZ, 1.5) + ravny('P', 'Q', 1) + ravny('P', 'R', 1)
s += dl('Q', 'P', '2x', ROZ, 5) + dl('P', 'R', '2x', ROZ, 5) + xm
V['PQ равна стороне PR прямоугольника PRFE, а PR = 2x.'] = f.risunok(s, f"{cv(ROZ, 'PQ = PR')} = 2x")

s = f.poly('PRFE', RED, .3, 1.3) + dl('P', 'E', 'x', RED) + dl('E', 'F', '2x', RED) + dl('R', 'P', '2x', RED) + xm
V['в P(PQRFE) две, а в P(PRFE) одна: x.'] = f.risunok(s, f"все стороны {cv(RED, 'PRFE')} измерены в x")

s = f.poly('PQRFE', BLUE, .12, 1.3) + dl('Q', 'P', '52', BLUE) + dl('P', 'E', '26', BLUE) + dl('E', 'F', '52', BLUE)
s += dl('R', 'Q', 'QR = ?', BLUE, 9) + xm26
V['в периметре PQRFE теперь неизвестна только сторона QR.'] = f.risunok(s, f"периметр {cv(BLUE, 'PQRFE')}")
s = f.poly('PQT', BLUE, .3, 1.3) + dl('Q', 'P', '52', BLUE) + dl('T', 'Q', '20', BLUE, 4) + xm26
s += f.txt('P', 'PT = ?', -7.6, 42, BLUE)
V['в периметре PQT известны PQ = 52 и QT = 20.'] = f.risunok(s, f"периметр {cv(BLUE, 'PQT')}")
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p-50-2.vis.json'))
