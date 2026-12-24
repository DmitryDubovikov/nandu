"""T2pp-O-2: точки в координатах, все данные, цепочка площадей и ответы; ответ один на многих фигурах; каждое данное нужно."""
from fractions import Fraction as F
from itertools import combinations, product


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def vek(a, b):
    return b[0] - a[0], b[1] - a[1]


def det(u, v):
    return u[0] * v[1] - u[1] * v[0]


def figura(G, N, J, gt=F(3, 2), jp=F(5), pv=F(2)):
    """gt = GT : TN, jp = JP : TP, pv = PV : NP; J — любая точка не на прямой GN; остальные точки строятся однозначно."""
    mezhdu = lambda a, b, t: tuple(F(a[i]) + t * (F(b[i]) - a[i]) for i in (0, 1))
    T = mezhdu(G, N, gt / (gt + 1))
    P = mezhdu(J, T, jp / (jp - 1))
    return T, P, mezhdu(N, P, 1 + pv)


def otvety(G, N, J, **kw):
    T, P, V = figura(G, N, J, **kw)
    k = 120 / S(G, J, T)
    s = lambda *p: k * S(*p)
    return (s(N, T, V), s(G, J, N, V)), (s(G, J, T), s(J, N, T), s(N, P, T), s(P, T, V), s(G, T, V)), (T, P, V)


VERNO, CEP = (60, 350), (120, 80, 20, 40, 90)
k = 0
for nx, jx, jy in product(range(5, 31, 5), range(-6, 25, 3), range(2, 20, 3)):
    G, N, J = (0, 0), (nx, 0), (jx, jy)
    o, m, (T, P, V) = otvety(G, N, J)
    assert vek(G, T) == tuple(F(3, 2) * q for q in vek(T, N))
    assert vek(J, P) == tuple(5 * q for q in vek(T, P))
    assert vek(P, V) == tuple(2 * q for q in vek(N, P))
    assert (o, m) == (VERNO, CEP) and sum(m) == o[1]
    # Объединение NPT и PTV перед сравнением NTV и GTV.
    assert o[0] == m[2] + m[3] and 2 * m[4] == 3 * o[0]
    c = (G, J, N, V)                                                 # выпуклый
    zn = [det(vek(c[i], c[(i + 1) % 4]), vek(c[(i + 1) % 4], c[(i + 2) % 4])) for i in range(4)]
    assert all(z < 0 for z in zn)
    otr = [vek(*q) for q in ((G, J), (J, N), (N, V), (G, V), (G, N), (J, P), (T, V))]
    assert all(det(u, v) != 0 for u, v in combinations(otr, 2))      # среди всех отрезков чертежа нет параллельных
    assert det(vek(J, T), vek(T, V)) != 0                            # T не на второй диагонали
    k += 1
print('ok: данные выполнены, цепочка 120 → 80 → 20 → 40 → 60 → 90, а) 60, б) 350 на', k, 'разных фигурах')

f = ((0, 0), (15, 0), (4, 9))
assert all(otvety(*f, **{q: z})[0] != VERNO for q, z in (('gt', F(2)), ('jp', F(4)), ('pv', F(1))))
print('ok: каждое сравнение отрезков нужно')
