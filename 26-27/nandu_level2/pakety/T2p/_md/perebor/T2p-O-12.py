"""T2p-O-12: BC и CE с шагом 1/4 см по данным; затем чертёж в координатах — каждое данное."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)

def d2(p, q): return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
nashli = [(F(b, 4), F(e, 4)) for b in range(1, 401) for e in range(1, 401)
          if 10 + 2 * F(b, 4) + 20 == 80 and 24 * F(e, 4) / 2 == 84]
assert nashli == [(25, 7)]
A, B, C, D, E = (0, 0), (0, 10), (20, 25), (20, 0), (F(72, 5), F(146, 5))
assert d2(A, B) == 10 ** 2 and d2(A, D) == 20 ** 2 and d2(B, C) == d2(C, D) == 25 ** 2
assert d2(B, E) == 24 ** 2 and d2(C, E) == 7 ** 2 and S(B, C, E) == 84
assert (E[0] - B[0]) * (E[0] - C[0]) + (E[1] - B[1]) * (E[1] - C[1]) == 0      # BE ⊥ CE
assert 10 + 25 + 25 + 20 == 80
assert (25 + 24 + 7, S(A, B, C, D)) == (56, 350)
print('ok: P(BCE) = 56, S(ABCD) = 350')
