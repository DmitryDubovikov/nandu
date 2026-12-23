"""T2pp-O-3: точки в координатах, данные, первая формула и ответы; единственность — на разных параллелограммах
перебираются все положения E на LN и D на JN с шагом 1/60, масштаб подобран по S(JLE) = 35."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
na = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
vek = lambda a, b: (b[0] - a[0], b[1] - a[1])
raz = lambda k, v: (k * v[0], k * v[1])
# J и концы сторон L, R; N = L + R − J
figury = [((0, 0), (3, 8), (19, 0)), ((0, 0), (-4, 9), (7, 1)), ((2, 1), (3, 8), (20, -3)), ((0, 0), (12, 5), (9, -6))]


def otvety(par=True):
    out, pol = set(), set()
    for J, L, R in figury:
        N = (L[0] + R[0] - J[0], L[1] + R[1] - J[1])
        if not par: N = na(L, N, F(5, 4))                       # не параллелограмм: проверка, что данное нужно
        for i in range(1, 60):
            for j in range(1, 60):
                E, D = na(L, N, F(i, 60)), na(J, N, F(j, 60))
                if vek(L, N) != raz(3, vek(L, E)) or vek(J, D) != raz(F(3, 5), vek(J, N)): continue
                q = 35 / S(J, L, E)
                assert q * S(J, L, N) == 105 and q * S(J, E, N) == 70
                assert S(J, D, R) + S(D, N, R) == S(J, N, R)
                assert S(J, D, R) * 5 == S(J, N, R) * 3         # первая формула
                pol.add((i, j)); out.add((q * S(J, D, R), q * S(D, E, N), q * S(J, E, N, R)))
    assert len(pol) == 1
    return out


assert otvety() == {(63, 28, 175)}, otvety()
assert otvety(par=False) != otvety()
print('ok: на', len(figury), 'разных параллелограммах один ответ: S(JDR) = 63, S(DEN) = 28, S(JENR) = 175')
