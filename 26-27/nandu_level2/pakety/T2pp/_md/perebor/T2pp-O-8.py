"""T2pp-O-8: квадрат HKRW, P = 96, D — середина HK, KF = 2·FR, PW = 5·RP, HT = RP. Площади по координатам, перебор стороны и точек."""
from fractions import Fraction as F
from itertools import product


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def otvety(per=True, sered=True, kf=True, pw=True, ht=True):
    """Точки — с шагом 1/12 стороны, сторона — целая от 1 до 40. Ответы (S(DFPT), доля)."""
    out = set()
    for q in range(1, 41):
        if per and 4 * q != 96: continue
        if not per and q not in (12, 24, 36): continue
        for d, k, r, t in product(range(1, 12), repeat=4):              # HD, KF, RP, HT в двенадцатых долях
            if sered and 2 * d != 12 or kf and k != 2 * (12 - k) or pw and 12 - r != 5 * r or ht and t != r: continue
            u = F(q, 12)
            H, K, R, W = (0, 0), (q, 0), (q, q), (0, q)
            D, f, P, T = (d * u, 0), (q, k * u), (q - r * u, q), (0, t * u)
            vse, fig = S(H, K, R, W), S(D, f, P, T)
            kuski = S(H, D, T), S(D, K, f), S(f, R, P), S(P, W, T)
            assert fig == vse - sum(kuski)                              # первая формула
            if per and sered and kf and pw and ht:
                assert (vse, kuski) == (576, (24, 96, 16, 200))
                st = [(b[0] - a[0], b[1] - a[1]) for a, b in zip((D, f, P, T), (f, P, T, D))]
                for i, a in enumerate(st):
                    b, z = st[(i + 1) % 4], st[(i + 2) % 4]
                    assert a[0] * b[0] + a[1] * b[1] != 0               # прямых углов нет
                    assert a[0] * z[1] != a[1] * z[0]                   # параллельных сторон нет
            out.add((fig, fig / vse))
    return out


o = otvety()
assert o == {(240, F(5, 12))}, o
assert all(len(otvety(**{x: False})) > 1 for x in ('per', 'sered', 'kf', 'pw', 'ht'))
print('ok: а) S(DFPT) = 240, б) 5/12 площади HKRW; S(HKRW) = 576, куски 24, 96, 16, 200; ответ один, лишних данных нет')
