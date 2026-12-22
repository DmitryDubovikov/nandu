"""Глава 13: точки в координатах, ВСЕ решения: целые AB > BC, EH и EF с шагом 1/12, несколько положений EF на CD; каждое данное нужно."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(*p):                                             # все отрезки края горизонтальны или вертикальны
    return sum(abs(p[i][0] - p[i - 1][0]) + abs(p[i][1] - p[i - 1][1]) for i in range(len(p)))
def nabory(bez='', do=80, n=12):                       # bez — выброшенное данное, n — шаг 1/n для EH и EF
    out = set()
    for ab in range(1, do):
        for bc in range(1, do):
            if bez != 'AB > BC' and ab <= bc: continue
            A, B, C, D = (0, 0), (ab, 0), (ab, bc), (0, bc)
            if bez != 'S(ABCD)' and S(A, B, C, D) != 72: continue
            if P(A, B, C, D) >= 46 and bez != 'P': continue              # вырез только удлиняет край
            for v12 in range(1, n * bc):               # 0 < EH < BC
                v = F(v12, n)
                for w12 in range(1, n * ab):           # 0 < EF < CD
                    w = F(w12, n)
                    if bez != 'S(EFGH)' and v * w != 30: continue
                    for k in (F(1, 7), F(4, 5)):       # место EF на CD условием не задано
                        d = (ab - w) * k
                        E, f, G, H = (d, bc), (d + w, bc), (d + w, bc - v), (d, bc - v)
                        if bez != 'P' and P(A, B, C, f, G, H, E, D) != 46: continue
                        assert S(E, f, G, H) == v * w
                        out.add((ab, bc, v, w, S(A, B, H)))
    return out
r = nabory()
print([tuple(map(str, t)) for t in sorted(r)])
assert r == {(12, 6, 5, 6, 6), (9, 8, 6, 5, 9)}
for bez in ('AB > BC', 'S(ABCD)', 'S(EFGH)', 'P'):
    zn = {t[4] for t in nabory(bez, do=80 if bez != 'S(ABCD)' else 24, n=1)}
    print('без', bez, '— значений S(ABH):', len(zn))
    assert zn != {6, 9}
assert any(ab * bc == 72 and v * w == 30 and ab + bc + v == 23 and v < bc and w < ab and ab > bc   # без «целые»
           for ab, bc in ((F(b, 7), F(504, b)) for b in range(60, 130)) for v in (23 - ab - bc,) if v > 0 and ab.denominator > 1 for w in (30 / v,))
print('ok: ровно два набора, S(ABH) = 6 или 9; без любого данного значения другие')
