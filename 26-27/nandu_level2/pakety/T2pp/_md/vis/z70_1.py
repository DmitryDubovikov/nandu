"""Рисунки задачи T2pp-70-1. PT ∥ QR; PF : FT = 5 : 2, QR = 2 · FT, PE : ER = 2 : 3; y вверх; прямых углов нет."""
import os
from ris import *
H = 4.6
PT = {'P': (0, H), 'Q': (1.4, 0), 'R': (5.4, 0), 'T': (7, H), 'F': (5, H), 'E': (2.16, H * .6)}
f = Ris(PT, ['PQ', 'QR', 'RT', 'PT', 'PR', 'QE', 'ET', 'EF'], U=11, mw=460, off={'Q': (-1.5, 4.4), 'R': (1.5, 4.4), 'E': (-3.4, 2.2)})
C = {'PQE': BLUE, 'QER': GREEN, 'PEF': GOLD, 'EFT': VIO, 'ERT': RED}
n = lambda t: cv(C[t], t)
p = lambda t, op=.42: f.poly(t, C[t], op)
def vnutri(t, s, dx=0, dy=1.1, size=3.4):
    return f.txt(tuple(sum(PT[q][i] for q in t) / 3 for i in (0, 1)), s, dx, dy, LAB, size)
def chasti(a, b, k):                                    # засечки: отрезок ab из k равных частей
    (x1, y1), (x2, y2) = f.xy(a), f.xy(b)
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ex, ey, e = -(y2 - y1) / d * 1.2, (x2 - x1) / d * 1.2, ''
    for i in range(k + 1):
        X, Y = x1 + (x2 - x1) * i / k, y1 + (y2 - y1) * i / k
        e += f"<line x1='{r2(X - ex)}' y1='{r2(Y - ey)}' x2='{r2(X + ex)}' y2='{r2(Y + ey)}' stroke='{LAB}' stroke-width='0.7' stroke-linecap='round'/>"
    return e
def vysota(v, a, b, dx, dy, k=.5, name="h"):                      # перпендикуляр из v на прямую ab, подпись h
    V0, A, B = PT[v], PT[a], PT[b]
    ux, uy = B[0] - A[0], B[1] - A[1]
    t = ((V0[0] - A[0]) * ux + (V0[1] - A[1]) * uy) / (ux * ux + uy * uy)
    O = (A[0] + ux * t, A[1] + uy * t)
    m = (V0[0] + (O[0] - V0[0]) * k, V0[1] + (O[1] - V0[1]) * k)
    return f.line(v, O, LAB, .7, True) + f.pryamoy(O, v, a, LAB) + f.txt(m, name, dx, dy, LAB)

V = {}
V['г) Чему равна площадь PQRT?'] = f.uslovie()
V['на пять треугольников PQE, QER, PEF, EFT и ERT.'] = f.risunok(''.join(p(t) for t in C) + ''.join(vnutri(t, t, dy=.65 if t == 'EFT' else 1.1, size=2.8) for t in C))
for k, q, ts in (('а', 'QRTE', ('QER', 'ERT')), ('б', 'EFTR', ('EFT', 'ERT')), ('в', 'PQEF', ('PQE', 'PEF')), ('г', 'PQRT', tuple(C))):
    s = ', '.join(ts[:-1]) + ' и ' + ts[-1]
    V['PQRT — все пять треугольников.' if k == 'г' else f'{q} состоит из {s}.'] = f.risunok(''.join(p(t, .5) for t in ts), f"{k}) площадь {q}: " + ', '.join(map(n, ts[:-1])) + ' и ' + n(ts[-1]))

s = p('PQE') + ''.join(p(t, .22) for t in C if t != 'PQE') + f.line('P', 'R', LAB, 1.2) + vnutri('PQE', '56') + vnutri('QER', '? ①', size=3)
s += vnutri('PEF', '? ④') + vnutri('EFT', '? ④', dy=.65, size=3) + vnutri('ERT', '? ③', size=3)
V['S(PQE) = 56 → S(QER) → S(PQR) → S(PRT)'] = f.risunok(
    s, f"площадь {n('PQE')} известна; на шаге ① добавим {n('QER')} и получим весь PQR. На шаге ② перейдём к PRT, на шагах ③ и ④ разделим его на части.")

osn = f.line('P', 'E', INK, 1.5) + f.line('E', 'R', INK, 1.5)
s = p('PQE') + p('QER') + osn + vysota('Q', 'P', 'R', 2.6, 2.4, .45, 'h₁')
V['S(PQE) : S(QER) = PE : ER'] = f.risunok(s, f"{n('PQE')} и {n('QER')}: высота h₁ из Q на прямую PR одна")
s = p('PEF') + p('EFT') + p('ERT') + osn + chasti('P', 'R', 5) + vysota('T', 'P', 'R', 2.6, 3, name='h₂')
s += f.txt((1.08, H * .8), '2', -2.4, 3.4, LAB) + f.txt((3.78, H * .3), '3', -2.4, 3.4, LAB)
V['PE : ER = S(PET) : S(ERT) = 2 : 3'] = f.risunok(
    s, f"PET ({n('PEF')} и {n('EFT')}) и {n('ERT')}: высота h₂ из T на прямую PR одна, в PE и ER соответственно 2 и 3 равные части")

PQR = f.poly('PQR', BLUE, .4)
PRT = f.poly('PRT', RED, .3)
s = PQR + PRT + f.line((0, 0), 'Q', LAB, .5, True) + f.line('P', (0, 0), LAB, .7, True) + f.pryamoy((0, 0), 'P', 'Q', LAB)
s += f.txt((0, H / 2), 'h', -2.2, 1, LAB)
s += f.line('R', (5.4, H), LAB, .7, True) + f.pryamoy((5.4, H), 'R', 'T', LAB) + f.txt((5.4, H / 2), 'h', 2.2, 1, LAB)
V['S(PRT) : S(PQR) = PT : QR'] = f.risunok(s, f"{cv(BLUE, 'PQR')} и {cv(RED, 'PRT')}: пунктир h — расстояние между параллельными PT и QR")
s = p('PEF') + p('EFT') + f.line('P', 'T', INK, 1.4) + chasti('P', 'T', 7) + vysota('E', 'P', 'T', 2.8, 1, name='h₃')
s += f.txt((2.5, H), '5', 0, -2.4, GOLD) + f.txt((6, H), '2', 0, -2.4, VIO)
V['PF : FT = S(PEF) : S(EFT) = 5 : 2'] = f.risunok(s, f"{n('PEF')} и {n('EFT')}: высота h₃ из E на прямую PT одна, в PF и FT соответственно 5 и 2 равные части")
s = PQR + PRT + f.line('P', 'T', INK, 1.4) + f.line('Q', 'R', INK, 1.4) + chasti('P', 'T', 7) + chasti('Q', 'R', 4)
s += f.txt((3.5, H), '7 частей', 0, -2.4, RED) + f.met('Q', 'R', '4 части', 'n', BLUE)
V['PT : QR = 7 : 4'] = f.risunok(s, f"основания {cv(RED, 'PRT')} и {cv(BLUE, 'PQR')} в одинаковых частях")
areas = {'PQE':56, 'QER':84, 'PEF':70, 'EFT':28, 'ERT':147}
s = ''.join(p(t) for t in C) + ''.join(vnutri(t, str(areas[t]), dy=.65 if t == 'EFT' else 1.1) for t in C)
V['Подпишем площади всех пяти треугольников на одном чертеже.'] = f.risunok(
    s, 'Все площади даны в см².', label='Площади пяти треугольников в квадратных сантиметрах')
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-70-1.vis.json'))
