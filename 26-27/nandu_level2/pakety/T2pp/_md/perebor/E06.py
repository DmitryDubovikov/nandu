"""Глава 6: точки в координатах, каждое данное и ответ; ответ один на разных фигурах; без параллельности ответ не единственный."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def figura(dn, ex, nakl=(1, 0)):
    """DN = dn, E = (ex, h), EF = 5/3 · DN вдоль единичного вектора nakl; h — из S(DEN) = 36."""
    h, ef = F(72) / dn, F(5, 3) * dn
    D, N, G, E = (0, 0), (dn, 0), (dn + ef, 0), (ex, h)
    f = (ex + ef * nakl[0], h + ef * nakl[1])
    assert nakl[0] ** 2 + nakl[1] ** 2 == 1 and f[1] > 0
    assert 3 * ef == 5 * dn and G[0] - N[0] == ef and S(D, E, N) == 36      # данные, кроме параллельности
    assert S(D, E, f, G) == S(D, E, N) + S(E, f, N) + S(N, f, G)            # куски покрывают DEFG
    return S(E, f, N), S(N, f, G), S(D, E, f, G), S(E, f, G)
otv = {figura(F(d), F(e, 2)) for d in range(3, 40, 3) for e in range(-4, 30)}
assert otv == {(60, 60, 156, 60)}                                               # DG ∥ EF: 442 разные фигуры, ответ один
bez = [figura(F(12), F(2), (F(24, 25), z * F(7, 25))) for z in (1, -1)]     # EF наклонена, прочие данные те же
assert all(b[0] != 60 and b[2] != 156 and b[3] != 60 for b in bez) and bez[0] != bez[1]
print('ok: S(EFN) = 60, S(NFG) = 60, S(DEFG) = 156, S(EFG) = 60 на 442 фигурах; без параллельности S(EFN), S(DEFG), S(EFG):',
      ' и '.join(f'{float(b[0])}, {float(b[2])}, {float(b[3])}' for b in bez))
