"""T2-30-1: точки в координатах, каждое данное и ответ; единственность — все длины с шагом 1/2 см."""
from math import dist, isclose

A, B, C, D, M = (0, 0), (30, 0), (30, 10), (0, 10), (15, 10)
K = (17.5, 10 + (400 - 17.5 ** 2) ** .5)
P = lambda *p: sum(dist(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
raven = lambda u, v: isclose(u, v, abs_tol=1e-9)
assert raven(dist(A, B), 3 * dist(B, C)) and raven(dist(D, M), dist(M, C))
assert raven(dist(D, K), 2 * dist(B, C)) and raven(dist(M, K), dist(B, C))
assert raven(P(A, B, C, M, K, D), 95)
assert raven(P(D, M, K), 45) and dist(A, B) * dist(B, C) == 300
assert D[0] < M[0] < K[0] < C[0] and K[1] > D[1]          # K над CD, между M и C, как на рисунке


def otvety(bez='', N=60):
    """Ответы (S(ABCD), P(DMK)) по всем длинам, кратным 1/2 см, без одного данного."""
    out = set()
    for h in range(1, N):                                  # BC в половинах сантиметра
        for w in (range(1, 2 * N) if bez == 'AB' else [3 * h]):
            for m in (range(1, w) if bez == 'M' else [w / 2]):
                for k in (range(1, 2 * N) if bez == 'DK' else [2 * h]):
                    for q in (range(1, 2 * N) if bez == 'MK' else [h]):
                        if not (m < k + q and k < m + q and q < m + k): continue       # треугольник DMK
                        if bez != '95' and w + h + (w - m) + q + k + h != 190: continue
                        out.add((w * h / 4, (m + k + q) / 2))
    return out


assert otvety() == {(300, 45)}
for bez in ('AB', 'M', 'DK', 'MK', '95'):
    n = len(otvety(bez)); print('без', bez, '— разных ответов', n); assert n > 1
print('ok: единственное решение, S(ABCD) = 300, P(DMK) = 45')
