"""T2pp-O-6: точки в координатах, данные, первая формула и ответы; единственность — на разных параллелограммах
перебираются все положения P на KM и E на UR с шагом 1/60, масштаб подобран по S(KPU) = 14."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
na = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
vek = lambda a, b: (b[0] - a[0], b[1] - a[1])
raz = lambda k, v: (k * v[0], k * v[1])
# U, K, R; M = K + R − U; первая фигура — чертёж условия, вторая — прямоугольник
figury = [((F(8, 5), 0), (0, 8), (F(108, 5), 0)), ((0, 0), (0, 5), (12, 0)), ((2, 1), (7, 9), (20, -3)), ((0, 0), (-4, 9), (7, 1))]


def otvety(bez=None):
    """bez — какое данное убрать: 'UE' или 'PM'."""
    out, pol = set(), set()
    for U, K, R in figury:
        M = (K[0] + R[0] - U[0], K[1] + R[1] - U[1])
        for i in range(1, 60):
            for j in range(1, 60):
                P, E = na(K, M, F(i, 60)), na(U, R, F(j, 60))
                if bez != 'UE' and vek(U, E) != raz(3, vek(K, P)): continue
                if bez != 'PM' and raz(3, vek(P, M)) != raz(4, vek(U, E)): continue
                q = 14 / S(K, P, U)
                kpu, pue, pme, mer = (q * S(*t) for t in ((K, P, U), (P, U, E), (P, M, E), (M, E, R)))
                assert kpu + pue + pme + mer == q * S(K, M, R, U) and pme + mer == q * S(P, M, R, E)
                if bez is None:
                    assert pue == 3 * kpu                      # первая формула
                    assert (kpu, pue, pme, mer) == (14, 42, 56, 28)
                pol.add((i, j)); out.add((pue / kpu, pme + mer, q * S(K, M, R, U)))
    return out, pol


out, pol = otvety()
assert out == {(3, 84, 140)} and pol == {(12, 36)}, (out, pol)
assert len(otvety('UE')[0]) > 1 and len(otvety('PM')[0]) > 1      # лишних данных нет
print('ok: на', len(figury), 'разных параллелограммах один ответ: S(PUE) : S(KPU) = 3, S(PMRE) = 84, S(KMRU) = 140; лишних данных нет')
