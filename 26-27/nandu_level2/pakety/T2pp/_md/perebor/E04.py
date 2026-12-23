"""Глава 4: точки в координатах, каждое данное, промежуточная площадь и ответ; единственность — на разных треугольниках
перебираются все положения D на BC и E на AD с шагом 1/60, масштаб подобран по S(BDE) = 45."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def na(a, b, t):                                        # точка на ab: t — доля пути от a к b
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
figury = [((7, 15), (0, 0), (20, 0)), ((2, 9), (0, 0), (20, 0)), ((-3, 7), (1, 1), (13, -4)), ((30, 5), (0, 0), (11, 2))]
otvety, polozheniya = set(), set()
for A, B, C in figury:
    for i in range(1, 60):
        for j in range(1, 60):
            D = na(B, C, F(i, 60)); E = na(D, A, F(j, 60))
            if S(A, B, D) != F(3, 2) * S(A, C, D) or S(A, C, E) != 2 * S(B, D, E): continue
            q = 45 / S(B, D, E)                         # во сколько раз изменить площади, чтобы S(BDE) = 45
            assert S(B, C, D) == 0 and S(A, D, E) == 0
            assert 2 * (D[0] - B[0]) == 3 * (C[0] - D[0]) and 2 * (D[1] - B[1]) == 3 * (C[1] - D[1])   # BD : DC = 3 : 2
            assert q * S(C, D, E) == 30 and q * S(A, C, E) == 90 and q * S(A, B, D) == 180
            assert S(A, B, E) + S(B, D, E) + S(C, D, E) + S(A, C, E) == S(A, B, C)
            polozheniya.add((i, j)); otvety.add((q * S(A, C, D), q * S(A, B, C)))
assert polozheniya == {(36, 15)} and otvety == {(120, 300)}
print('ok: на', len(figury), 'разных треугольниках один ответ: S(ACD) = 120, S(ABC) = 300')
