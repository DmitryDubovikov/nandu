"""Глава 5: точки в координатах, каждое данное и ответ, единственность решения; сравнение с вычитанием из описанного прямоугольника."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d2(p, q): return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

# Пример 1: CD и BC с шагом 1/2 до 100 см
n1 = []
for a in range(1, 201):
    for b in range(1, 201):
        w, h = F(a, 2), F(b, 2)
        ce, de = w * 4 / 5, w * 3 / 5
        if w + ce + de != 60 or 2 * (w + h) != 94: continue
        ex = (de ** 2 - ce ** 2 + w ** 2) / (2 * w)              # E над CD: по длинам DE и CE
        ey = ce * de / w                                        # высота прямоугольного CDE на CD
        A, B, C, D, f, E = (0, 0), (w, 0), (w, h), (0, h), (w + de, 0), (ex, h + ey)
        assert d2(D, E) == de ** 2 and d2(C, E) == ce ** 2
        assert (E[0] - D[0]) * (E[0] - C[0]) + (E[1] - D[1]) * (E[1] - C[1]) == 0      # CE ⊥ DE
        assert d2(B, f) == d2(D, E)                                                     # BF = DE
        assert S(B, C, E, D) == S(B, C, D) + S(C, D, E) and S(A, f, C, E, D) == S(A, f, C, D) + S(C, D, E)
        n1.append((w, h, S(B, C, E, D), S(A, f, C, E, D)))
print([tuple(map(str, t)) for t in n1])
assert n1 == [(25, 22, 425, 865)]

# Пример 2: AB, BC, сторона квадрата с шагом 1/2 до 60 см
n2 = []
for a in range(1, 121):
    for b in range(1, 121):
        w, h = F(a, 2), F(b, 2)
        if 3 * w != 4 * h or 2 * (w + h) != 56: continue
        for q in range(1, 121):
            s = F(q, 2)
            if s * s != 100: continue
            A, B, C, D, E, f, G = (0, 0), (w, 0), (w, h), (0, h), (w + s, h), (w + s, h + s), (w, h + s)
            kuski = [S(C, E, G), S(A, C, E), S(A, C, G)]
            assert S(A, E, G) == sum(kuski)                      # C внутри AEG
            opis = (w + s) * (h + s) - w * (h + s) / 2 - (w + s) * h / 2 - s * s / 2     # прямоугольник и три куска: 4 площади против 3
            assert opis == S(A, E, G)
            assert S(A, B, C, E, G) == S(A, B, G) + S(C, E, G)
            n2.append((w, h, s, S(A, E, G), S(A, B, C, E, G)))
print([tuple(map(str, t)) for t in n2])
assert n2 == [(16, 12, 10, 190, 226)]
print('ok: пример 1 — S(BCED) = 425, S(AFCED) = 865; пример 2 — S(AEG) = 190, S(ABCEG) = 226; решения единственные')
