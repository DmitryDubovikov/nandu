"""T2p-O-2: точки в координатах, все данные и ответы; AB и BC свободны, шаг 1/4 до 60 см."""
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
def L(p, q):
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
def P(*p):
    return sum(L(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
def na(p, a, b):
    """p лежит на отрезке ab"""
    return abs(L(p, a) + L(p, b) - L(a, b)) < 1e-9
eq = lambda u, v: abs(u - v) < 1e-7
nashli = []
for i in range(1, 241):
    for j in range(1, 241):
        w, h = i / 4, j / 4
        if w <= 9: continue                                      # F внутри CD
        A, B, C, D, E, F = (0, 0), (w, 0), (w, h), (0, h), (w + 14, 0), (w - 9, h)
        if eq(S(B, E, F), 84) and eq(P(A, B, C, D), 74):
            assert na(B, A, E) and na(F, C, D) and L(B, E) == 14 and L(C, F) == 9
            nashli.append((w, h, S(A, E, F), S(D, E, F)))
print(nashli)
assert nashli == [(25, 12, 234, 96)]
print('ok: единственное решение, S(AEF) = 234, S(DEF) = 96')
