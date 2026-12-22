"""T2p-O-3: точки в координатах, все данные и ответы; BH и HC свободны, шаг 1/4 до 100 см."""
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
for i in range(1, 401):
    for j in range(1, 401):
        u, v = i / 4, j / 4
        B, H, C, A = (0, 0), (u, 0), (u + v, 0), (u, 24)
        if not (eq(L(A, B), 26) and eq(L(A, C), 40)): continue   # AB = 26, AC = 25 + 15
        D = (C[0] + (A[0] - C[0]) * 15 / 40, 24 * 15 / 40)
        E = (C[0] - 20, 0)
        if E[0] > 0 and eq(S(B, C, D), 189):
            assert na(D, A, C) and na(E, B, C) and na(H, B, C) and eq(L(A, D), 25) and eq(L(C, D), 15) and eq(L(C, E), 20)
            nashli.append(tuple(round(q, 6) for q in (u + v, P(A, B, C), S(B, D, E), S(A, B, C))))
print(nashli)
assert nashli == [(42, 108, 99, 504)]
print('ok: единственное решение, P(ABC) = 108, S(BDE) = 99')
