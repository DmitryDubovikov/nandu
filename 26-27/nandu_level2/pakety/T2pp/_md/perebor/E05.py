"""Глава 5: точки в координатах, каждое данное, промежуточная площадь и ответ; единственность (длины с шагом 1/2 см)."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


# свободны KT, TL, LM, TP; периметр KTPQ = 40 ⇒ KT и TP меньше 20
R = [F(i, 2) for i in range(1, 121)]
n = []
for kt in R[:39]:
    for tl in R:
        if kt != 3 * tl: continue
        for lm in R:
            if 2 * lm != 3 * (kt + tl): continue
            for tp in R[:39]:
                K, T, L, M, P, Q = (0, 0), (kt, 0), (kt + tl, 0), (kt + tl, lm), (kt, -tp), (0, -tp)
                if S(K, T, P, Q) * 3 == S(K, M, L, T, P, Q) and 2 * (kt + tp) == 40:
                    assert S(K, L, M) == 2 * S(K, T, P, Q)
                    n.append((kt, tl, lm, tp, S(K, T, P, Q), S(K, M, L, T, P, Q), S(T, L, M), S(K, L, M), S(K, M, T, P, Q)))
print([tuple(map(str, t)) for t in n])
assert n == [(12, 4, 24, 8, 96, 288, 48, 192, 240)]
# без шага: TL = t, KT = 3t, LM = 6t; из данного о площадях 12t² = 2 · 3t · TP ⇒ TP = 2t при любом t; 2 · (3t + 2t) = 40 ⇒ t = 4
for t in (F(1), F(7, 3), F(4), F(11, 2)):
    K, T, L, M = (0, 0), (3 * t, 0), (4 * t, 0), (4 * t, 6 * t)
    tp = S(K, L, M) / 2 / (3 * t)
    assert tp == 2 * t and S(K, M, L, T, (3 * t, -tp), (0, -tp)) == 3 * S(K, T, (3 * t, -tp), (0, -tp))
    assert (2 * (3 * t + tp) == 40) == (t == 4)
print('ok: единственное решение x = 4, TP = 8; S(KLM) = 192, S(KMTPQ) = 240')
