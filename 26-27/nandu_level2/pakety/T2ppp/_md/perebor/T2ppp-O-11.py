"""T2ppp-O-11: бассейн BNSZ = BN × NS, дорожка ширины w, внешний край DGMV; NS — по сетке 1/4 м, всё — по координатам."""
from fractions import Fraction as F


def sh(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def otvety(bn=20, w=4, per=104):
    """Все пары (GM, S(BNSZ)); per=None — без периметра DGMV."""
    out = set()
    for k in range(1, 241):
        ns = F(k, 4)
        B, N, S, Z = (0, 0), (bn, 0), (bn, ns), (0, ns)
        D, G, M, V = (-w, -w), (bn + w, -w), (bn + w, ns + w), (-w, ns + w)
        dg, gm = G[0] - D[0], M[1] - G[1]
        assert dg == w + bn + w                                 # первая формула
        if per is None or 2 * (dg + gm) == per:
            out.add((gm, sh(B, N, S, Z)))
    return out


assert otvety() == {(24, 320)}, otvety()
bez = lambda k, vs: set().union(*(otvety(**{k: v}) for v in vs))
assert len(bez('bn', range(1, 41))) > 1 and len(bez('w', [F(k, 2) for k in range(1, 11)])) > 1 and len(otvety(per=None)) > 1
print('ok: GM = 24, S(BNSZ) = 320; решение одно, лишних данных нет')
