"""Глава 2: точки в координатах, каждое данное, промежуточная площадь и ответ; единственность — на разных
четырёхугольниках перебираются все положения O на диагоналях с шагом 1/70, масштаб подобран по S(HOR) = 75."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def vec(a, b):
    return (b[0] - a[0], b[1] - a[1])
def kr(u, v):
    return u[0] * v[1] - u[1] * v[0]
def sk(u, v):
    return u[0] * v[0] + u[1] * v[1]
O = (F(0), F(0))
# направления диагоналей: вектор BR и вектор HV; первая фигура — чертёж условия
figury = [((F(14), F(-7, 5)), (F(-49, 10), F(-63, 5))), ((F(10), F(0)), (F(3), F(-9))), ((F(9), F(4)), (F(5), F(-20))), ((F(30), F(-1)), (F(-8), F(-6)))]
otvety, polozheniya = set(), set()
for br, hv in figury:
    for i in range(1, 70):
        for j in range(1, 70):
            u, v = F(i, 70), F(j, 70)                          # BO = u · BR, HO = v · HV
            B, R_ = (-u * br[0], -u * br[1]), ((1 - u) * br[0], (1 - u) * br[1])
            H, V = (-v * hv[0], -v * hv[1]), ((1 - v) * hv[0], (1 - v) * hv[1])
            ov = vec(O, V)
            if tuple(2 * q for q in vec(H, V)) != tuple(7 * q for q in ov): continue         # 2 · HV = 7 · OV
            if S(B, O, V) != F(4, 3) * S(O, R_, V): continue                                 # S(BOV) = 4/3 · S(ORV)
            P = [B, H, R_, V]
            st = [vec(P[k], P[(k + 1) % 4]) for k in range(4)]
            pov = [kr(st[k], st[(k + 1) % 4]) for k in range(4)]
            assert all(q > 0 for q in pov) or all(q < 0 for q in pov)                    # выпуклый
            assert kr(st[0], st[2]) != 0 and kr(st[1], st[3]) != 0                       # не трапеция
            if (br, hv) == figury[0]:                                                    # на чертеже нет прямых углов
                assert (B, H, R_, V) == ((-8, F(4, 5)), (F(7, 2), 9), (6, F(-3, 5)), (F(-7, 5), F(-18, 5)))
                assert all(sk(st[k], st[(k + 1) % 4]) != 0 for k in range(4)) and sk(br, hv) != 0
            q = 75 / S(H, O, R_)
            assert q * S(H, O, R_) == 75 and q * S(O, R_, V) == 30 and q * S(B, O, V) == 40 and q * S(B, O, H) == 100
            polozheniya.add((br, hv, u, v)); otvety.add((q * S(B, R_, V), q * S(B, H, R_, V)))
assert len(polozheniya) == len(figury) == len({q[:2] for q in polozheniya}) and len({q[2:] for q in polozheniya}) == 1 and otvety == {(70, 245)}
print('ok: на', len(figury), 'разных четырёхугольниках один ответ: S(BRV) = 70, S(BHRV) = 245')
