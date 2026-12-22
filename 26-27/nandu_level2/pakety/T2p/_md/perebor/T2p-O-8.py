"""T2p-O-8: CD с шагом 1/2; каждое данное и ответ по координатам."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
nashli = []
A, B, C, E, f = (0, 0), (0, 6), (12, 0), (22, 0), (22, 14)
for cd2 in range(1, 401):
    D = (12, F(cd2, 2))
    if S(A, B, D, C) == 150:
        nashli.append((D[1], S(C, D, f, E), S(B, D, f)))
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(19, 165, 95)]
print('ok: единственное решение, S(CDFE) = 165, S(BDF) = 95')
