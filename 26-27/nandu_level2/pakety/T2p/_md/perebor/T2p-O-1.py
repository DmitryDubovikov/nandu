"""T2p-O-1: точки в координатах, все данные и ответы; BC и CD свободны, шаг 1/4 до 60 см."""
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
        bc, cd = i / 4, j / 4
        ab = bc + 4
        A, B, C = (ab, 0), (0, 0), (0, bc)                       # угол ABC прямой
        ac = L(A, C)
        D = (C[0] + bc / ac * cd, C[1] + ab / ac * cd)           # CD перпендикулярна AC, D и B по разные стороны от AC
        if eq(L(A, D), cd + 8) and eq(P(A, B, C), 48) and eq(P(A, C, D), 70) and eq(P(A, B, C, D), 78):
            assert eq((A[0] - C[0]) * (D[0] - C[0]) + (A[1] - C[1]) * (D[1] - C[1]), 0)
            assert (A[0] - C[0]) * (D[1] - C[1]) - (A[1] - C[1]) * (D[0] - C[0]) > 0
            assert eq(P(A, B, C, D), P(A, B, C) + P(A, C, D) - 2 * ac)
            nashli.append(tuple(round(v, 6) for v in (ab, bc, cd, L(A, D), ac, S(A, B, C), S(A, C, D))))
print(nashli)
assert nashli == [(16, 12, 21, 29, 20, 96, 210)]
print('ok: единственное решение, S(ABC) = 96, S(ACD) = 210')
