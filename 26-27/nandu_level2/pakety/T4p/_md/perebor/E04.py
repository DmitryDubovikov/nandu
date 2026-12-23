"""Глава 4: 11 ступенек, на ступеньке 2 стоит 5, на ступеньке 9 стоит 8, сумма любых трёх подряд 20.
Повтор нигде не предполагается: лестница строится только из условия на суммы."""
from fractions import Fraction

N, M, SUM, GIVEN = 11, 3, 20, {2: 5, 9: 8}
ANS = [7, 5, 8, 7, 5, 8, 7, 5, 8, 7, 5]


def ok(r):
    return all(sum(r[i:i + M]) == SUM for i in range(N - M + 1)) and all(r[n - 1] == x for n, x in GIVEN.items())


# 1. перебор чисел ступенек 1 и 2, остальные — только из «сумма трёх подряд 20»
found = []
for p in range(-200, 201):
    for q in range(-200, 201):
        r = [p, q]
        while len(r) < N:
            r.append(SUM - r[-1] - r[-2])
        if ok(r):
            found.append(r)
assert found == [ANS], found

# 2. среди любых (дробных) чисел решение одно: ранг системы равен 11
rows = [[int(i <= j < i + M) for j in range(N)] for i in range(N - M + 1)] + [[int(j == n - 1) for j in range(N)] for n in GIVEN]
A, rank = [[Fraction(x) for x in r] for r in rows], 0
for c in range(N):
    p = next((i for i in range(rank, len(A)) if A[i][c]), None)
    if p is None:
        continue
    A[rank], A[p] = A[p], A[rank]
    for i in range(rank + 1, len(A)):
        f = A[i][c] / A[rank][c]
        A[i] = [x - f * y for x, y in zip(A[i], A[rank])]
    rank += 1
assert rank == N

# 3. таблица: разность равенств соседних троек i…i+2 и i+1…i+3 — это v(i+3) − v(i), строк 8
eq = rows[:N - M + 1]
tab = []
for i in range(len(eq) - 1):
    d = [b - a for a, b in zip(eq[i], eq[i + 1])]
    assert d.count(1) == 1 and d.count(-1) == 1 and d.count(0) == N - 2
    tab.append((d.index(1) + 1, d.index(-1) + 1))
assert tab == [(4, 1), (5, 2), (6, 3), (7, 4), (8, 5), (9, 6), (10, 7), (11, 8)]

# 4. промежуточные числа решения и ловушки
v = dict(enumerate(ANS, 1))
assert v[9] == v[6] == v[3] == 8 and v[2] == 5 and v[1] == 20 - 13 == 7
wrong = [(8, 5, 7)[i % 3] for i in range(N)]
assert sum(wrong[:3]) == SUM and wrong[8] == 7
assert 4 * 3 == 12 and ANS[-1] == 5
print('OK', ANS)
