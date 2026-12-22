"""T2-O-3: пятиугольник ABCDE, отрезки AC и AD. Координаты в см, y вверх: AB = 13, BC = 15, CD = 14, DE = 12, AE = 17, AC = AD = 20."""
from ris import *


def vershina(p, q, dp, dq):
    """Точка на расстоянии dp от p и dq от q, справа от направления p → q."""
    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
    ex, ey = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    t = (dp ** 2 - dq ** 2 + n ** 2) / (2 * n)
    k = (dp ** 2 - t ** 2) ** .5
    return p[0] + t * ex + k * ey, p[1] + t * ey - k * ex


C, D = (0, 0), (14, 0)
A = (7, (20 ** 2 - 7 ** 2) ** .5)
PT = {'A': A, 'B': vershina(A, C, 13, 15), 'C': C, 'D': D, 'E': vershina(D, A, 12, 17)}
f = Ris(PT, ['AB', 'BC', 'CD', 'DE', 'EA', 'AC', 'AD'], U=3.4, mw=340,
        off={'A': (0, -2.2), 'B': (-3.2, 1.2), 'C': (-1.6, 4.4), 'D': (1.6, 4.4), 'E': (3.2, 1.2)})
V = {'б) Чему равен периметр ABCD?': f.uslovie(mw=320)}


def vnutr(tri, d=.55):
    """Контур треугольника, сдвинутый внутрь на d: у общего отрезка видны две линии, по одной от каждого куска."""
    P = [PT[q] for q in tri]
    dl = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
    a = [dl(P[1], P[2]), dl(P[0], P[2]), dl(P[0], P[1])]
    c = [sum(a[i] * P[i][j] for i in range(3)) / sum(a) for j in (0, 1)]
    S2 = abs((P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1]))
    k = 1 - d / (S2 / sum(a))
    return [(c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k) for p in P], c


s = ''
for tri, n, col in (('ABC', '48', GREEN), ('ACD', '54', BLUE), ('ADE', '49', VIO)):
    P, c = vnutr(tri)
    s += f.poly(P, col, .22, 1.1) + f.txt(c, n, 0, 1.2, col, 3.8)
V['P(ABCDE) = P(ABC) + P(ACD) + P(ADE) − 2 · AC − 2 · AD = 71'] = f.risunok(
    s, f"Вдоль AC идут линии {cv(GREEN, 'ABC')} и {cv(BLUE, 'ACD')}, вдоль AD — линии {cv(BLUE, 'ACD')} и {cv(VIO, 'ADE')}.")
zapisat(V, __file__.replace('vis/zO_3.py', 'T2-O-3.vis.json'))
