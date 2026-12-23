"""T2pp-O-4: S(GJM) = 4/5·S(GMZ), S(GMS) = 5/3·S(MSZ), S(MSZ) = 15. Площади по координатам, перебор M, S и вершины G."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


DOLI = sorted({F(i, n) for n in range(2, 19) for i in range(1, n)})


def otvety(d1=True, d2=True, d3=True):
    """J = (0, 0), Z = (z, 0); m = JM : JZ, t = SZ : GZ. Ответы (JM : MZ, SZ : GZ, S(GJZ)) и число разных фигур."""
    out, figur = set(), 0
    for z in (9, 18):
        for gx in (-4, 5, 13, 25):
            for m in DOLI:
                for t in DOLI:
                    J, Z, M, G = (F(0), F(0)), (F(z), F(0)), (m * z, F(0)), (F(gx), F(1))
                    T = (Z[0] + t * (G[0] - Z[0]), t)
                    # высоту подбираем по третьему данному: площади растут пропорционально высоте
                    for h in ([15 / S(M, T, Z)] if d3 else [F(8), 15 / S(M, T, Z)]):
                        g, s = (G[0], h), (T[0], T[1] * h)
                        gjm, gmz, gms, msz, vse = S(g, J, M), S(g, M, Z), S(g, M, s), S(M, s, Z), S(g, J, Z)
                        assert gms + msz == gmz and gjm + gmz == vse
                        if d1 and gjm != F(4, 5) * gmz or d2 and gms != F(5, 3) * msz: continue
                        assert not d3 or msz == 15
                        jm, mz = M[0] - J[0], Z[0] - M[0]
                        assert jm / mz == gjm / gmz                       # первая формула
                        if d1 and d2 and d3: assert (gjm, gmz, gms) == (32, 40, 25)
                        out.add((jm / mz, t, vse)); figur += 1
    return out, figur


o, k = otvety()
assert o == {(F(4, 5), F(3, 8), 72)} and k >= 2, (o, k)
assert all(len(otvety(**{x: False})[0]) > 1 for x in ('d1', 'd2', 'd3'))
print(f'ok: а) JM : MZ = 4 : 5, б) SZ : GZ = 3 : 8, в) S(GJZ) = 72; GMS = 25, GMZ = 40, GJM = 32; {k} разных фигур, ответ один, лишних данных нет')
