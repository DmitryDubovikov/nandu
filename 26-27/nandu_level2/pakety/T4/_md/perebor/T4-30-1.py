"""T4-30-1: капли на паутине. Перебор прямо по условию: m — центр; t, l, r — ближние узлы; T, L, R — крайние."""
from fractions import Fraction as F
SUM = 474
rng = range(0, SUM + 1)
sols = []
for m in rng:                                   # все целые наборы от 0 до 474: каждая связь проверяется прямо
    for t in [t for t in rng if 2 * t == m]:
        for T in [T for T in rng if t == 2 * T]:
            for l in [l for l in rng if l == 2 * m]:
                for L in [L for L in rng if 2 * l == L]:
                    for r in [r for r in rng if r == 3 * m]:
                        for R in [R for R in rng if 3 * r == R]:
                            if m + t + T + l + L + r + R == SUM:
                                sols.append(dict(T=T, t=t, m=m, l=l, L=L, r=r, R=R))
print('решения:', sols)
assert sols == [dict(T=6, t=12, m=24, l=48, L=96, r=72, R=216)]

# единственность и среди дробных: ранг системы 7 × 7 (порядок m, t, T, l, L, r, R)
A = [[1, -2, 0, 0, 0, 0, 0], [0, 1, -2, 0, 0, 0, 0], [-2, 0, 0, 1, 0, 0, 0], [0, 0, 0, -2, 1, 0, 0],
     [-3, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, -3, 1], [1] * 7]
M = [[F(v) for v in row] for row in A]; rank = 0
for j in range(7):
    p = next((i for i in range(rank, 7) if M[i][j]), None)
    if p is None: continue
    M[rank], M[p] = M[p], M[rank]
    for i in range(rank + 1, 7):
        k = M[i][j] / M[rank][j]; M[i] = [a - k * b for a, b in zip(M[i], M[rank])]
    rank += 1
print('ранг системы:', rank); assert rank == 7

# числа решения
K = dict(T=1, t=2, m=4, l=8, L=16, r=12, R=36)
assert sum(K.values()) == 79 and all(sols[0][p] == 6 * k for p, k in K.items())
assert [x for x in range(1, SUM + 1) if 79 * x == SUM] == [6]
# ловушки
a1 = 1 + (2 + 4) + (2 + 4) + (3 + 9)            # все нити растут от центра
a2 = (1 + 2 + 4) + (4 + 8 + 16) + (4 + 12 + 36)  # центр посчитан трижды
a3 = 1 + F(1, 2) + F(1, 4) + 2 + 4 + 3 + 9       # x в центре
print('ловушки:', a1, a2, a3, '| x =', F(SUM, a1), F(SUM, a2), SUM / a3)
assert a1 == 25 and a2 == 87 and SUM % a1 and SUM % a2 and SUM / a3 == 24
print('OK')
