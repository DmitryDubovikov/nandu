"""Глава 2: точки в координатах, каждое данное и ответ, единственность решения (все длины с шагом 1/2 см)."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d(p, q):                                   # длина отрезка, параллельного оси
    assert p[0] == q[0] or p[1] == q[1]
    return abs(p[0] - q[0]) + abs(p[1] - q[1])
nashli = []
for w2 in range(1, 120):                       # AB, BC: периметр 120 ⇒ каждая сторона меньше 60
    for h2 in range(1, 120):
        for g2 in range(1, h2):                # G внутри BC
            w, h, g = F(w2, 2), F(h2, 2), F(g2, 2)
            A, B, C, D, G = (0, 0), (w, 0), (w, h), (0, h), (w, g)
            if d(A, B) + d(B, C) + d(C, D) + d(D, A) != 120 or d(A, B) != 4 * d(C, G) or 2 * d(B, G) != 5 * d(C, G):
                continue
            for b2 in range(1, 401):
                E, f = (w + F(b2, 2), 0), (w + F(b2, 2), g)
                if d(B, E) != 3 * d(C, G): continue
                nashli.append((w, h, g, F(b2, 2), S(D, G, f), S(D, B, G)))
                for T in ((D, G, f), (D, B, G)):       # прямого угла нет ни в одном из треугольников
                    for i in range(3):
                        p, q, r = T[i], T[i - 1], T[i - 2]
                        assert (q[0] - p[0]) * (r[0] - p[0]) + (q[1] - p[1]) * (r[1] - p[1]) != 0
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(32, 28, 20, 24, 96, 320)]
print('ok: единственное решение, S(DGF) = 96, S(DBG) = 320')
