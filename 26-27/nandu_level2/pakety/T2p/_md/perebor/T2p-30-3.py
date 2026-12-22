"""T2p-30-3: точки в координатах, каждое данное и ответ; единственность — BF, AB, CD с шагом 1/2 см."""
from fractions import Fraction as Q
from math import isqrt


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / Q(2)


def dl(p, q):
    """Длина отрезка точно; None, если она не рациональна."""
    t = Q(p[0] - q[0]) ** 2 + Q(p[1] - q[1]) ** 2
    n, m = isqrt(t.numerator), isqrt(t.denominator)
    return Q(n, m) if n * n == t.numerator and m * m == t.denominator else None


def P(*p):
    d = [dl(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]
    return None if None in d else sum(d)


nashli = []
for w2 in range(1, 78):
    for h2 in range(1, 78):
        w, h = Q(w2, 2), Q(h2, 2)                       # BF, AB
        v = w * 3 / 5                                   # 3BF = 5FC
        for H2 in range(1, 137):
            H = Q(H2, 2)                                # CD
            A, B, C, D, E, F = (0, h), (0, 0), (w + v, 0), (w + v, H), (w, h), (w, 0)
            if P(A, B, F, E) != 76 or P(F, C, D, E) != 66 or P(A, B, C, D, E) != 106: continue
            nashli.append((w, h, v, H, S(D, E, F), S(B, C, E)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(20, 18, 12, 23, 108, 288)]
# без сетки: EF = (76 + 66 − 106) : 2, BF = 38 − EF, FC = 3/5 BF; CD + DE = 66 − EF − FC,
# DE² = FC² + (CD − EF)² — уравнение на CD линейное, корень один
h = Q(76 + 66 - 106, 2); w = 38 - h; v = w * 3 / 5; s = 66 - h - v
H = (s * s - v * v - h * h) / (2 * (s - h))
assert (h, w, v, H) == (18, 20, 12, 23)


# лишнего данного нет: без любого числового данного ответов несколько
def otvety(bez):
    out = set()
    for w2 in range(1, 118):
        for h2 in range(1, 118):
            w, h = Q(w2, 2), Q(h2, 2)
            if bez != '76' and 2 * (w + h) != 76: continue
            for v in ([Q(i, 2) for i in range(1, 60)] if bez == '3BF = 5FC' else [w * 3 / 5]):
                s1, s2 = 66 - h - v, 106 - 2 * w - h - v           # CD + DE из 66 и из 106
                if bez not in ('66', '106') and s1 != s2: continue
                s = s2 if bez == '66' else s1
                if s <= h: continue
                H = (s * s - v * v - h * h) / (2 * (s - h))
                if h < H < s: out.add((h * v / 2, (w + v) * h / 2))   # CD длиннее EF, как на чертеже
    return out


assert otvety('') == {(108, 288)}
for bez in ('3BF = 5FC', '76', '66', '106'):
    n = len(otvety(bez)); print('без', bez, '— разных ответов', n); assert n > 1
print('ok: единственное решение, S(DEF) = 108, S(BCE) = 288')
