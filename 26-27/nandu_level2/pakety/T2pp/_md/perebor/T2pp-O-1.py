"""T2pp-O-1: DN = 7·GN, NS = 2·GN, S(GWN) = 16. Площади по координатам, перебор положений G, N, S и вершины W."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def otvety(dn=True, ns=True, s16=True):
    """D = (0, 0), прямая DS — ось x; G лежит на DN, N лежит на DS. Ответы (а, б, в) и число разных фигур."""
    out, figur = set(), 0
    for n in range(2, 29):
        for g in range(1, n):
            for s in range(n + 1, 40):
                if dn and n != 7 * (n - g) or ns and s - n != 2 * (n - g): continue
                for wx in (-3, 0, 5, 11, 30):
                    for h in ([F(32, n - g)] if s16 else [F(4), F(32, n - g)]):   # S(GWN) = 16 ⇒ высота одна
                        D, G, N, E, W = (0, 0), (g, 0), (n, 0), (s, 0), (wx, h)
                        dwg, gwn, nws = S(D, W, G), S(G, W, N), S(N, W, E)
                        assert not s16 or gwn == 16
                        assert dwg * (n - g) == gwn * g                           # первая формула
                        assert dwg + gwn + nws == S(D, W, E) and gwn + nws == S(G, W, E)
                        out.add((dwg / gwn, S(G, W, E), S(D, W, E))); figur += 1
    return out, figur


o, k = otvety()
assert o == {(6, 48, 144)} and k >= 2, (o, k)
assert all(len(otvety(**{x: False})[0]) > 1 for x in ('dn', 'ns', 's16'))
print(f'ok: а) 6, б) S(GWS) = 48, в) S(DWS) = 144; DWG = 96, NWS = 32; {k} разных фигур, ответ один, лишних данных нет')
