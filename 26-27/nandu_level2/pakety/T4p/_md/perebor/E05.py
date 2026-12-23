"""Глава 5: 14 банок, в банках 7, 8, 14 лежит 9, 6, 10 монет, в любых пяти подряд 40, всего 113.
Повтор нигде не предполагается: ряд строится только из условия на суммы."""
from fractions import Fraction
from itertools import product

N, M, SUM, TOTAL, GIVEN = 14, 5, 40, 113, {7: 9, 8: 6, 14: 10}
ANS = [8, 9, 6, 10, 7, 8, 9, 6, 10, 7, 8, 9, 6, 10]


def ok(r):
    return (all(sum(r[i:i + M]) == SUM for i in range(N - M + 1)) and sum(r) == TOTAL
            and all(r[n - 1] == x for n, x in GIVEN.items()))


# 1. перебор банок 1–4 (целые от 0 до 40), остальные — только из «в пяти подряд 40»
found = []
for start in product(range(SUM + 1), repeat=M - 1):
    if sum(start) > SUM:
        continue
    r = list(start)
    while len(r) < N:
        r.append(SUM - sum(r[-(M - 1):]))
    if ok(r):
        found.append(r)
assert found == [ANS], found

# 2. среди любых (дробных) чисел решение одно: ранг системы равен 14; без суммы 113 он равен 13
def rank(rows):
    A, k = [[Fraction(x) for x in r] for r in rows], 0
    for c in range(N):
        p = next((i for i in range(k, len(A)) if A[i][c]), None)
        if p is None:
            continue
        A[k], A[p] = A[p], A[k]
        for i in range(k + 1, len(A)):
            f = A[i][c] / A[k][c]
            A[i] = [x - f * y for x, y in zip(A[i], A[k])]
        k += 1
    return k


win = [[int(i <= j < i + M) for j in range(N)] for i in range(N - M + 1)]
giv = [[int(j == n - 1) for j in range(N)] for n in GIVEN]
assert rank(win + giv + [[1] * N]) == N and rank(win + giv) == N - 1

# 3. промежуточные числа решения
v = dict(enumerate(ANS, 1))
assert all(v[i + M] == v[i] for i in range(1, N - M + 1))
assert v[2] == v[7] == 9 and v[3] == v[8] == 6 and v[4] == v[9] == v[14] == 10
assert divmod(N, M) == (2, 4)
assert [sum(ANS[p - 1:q]) for p, q in ((1, 5), (6, 10), (11, 14))] == [40, 40, 33]
assert ANS[10:] == ANS[:4] and 40 * 2 + sum(ANS[:4]) == TOTAL
assert 9 + 6 + 10 == 25 and TOTAL - 80 == 33 and 33 - 25 == v[1] == 8
assert 8 + 9 + 6 + 10 == 33 and 40 - 33 == v[5] == 7

# 4. ловушки
assert 40 * 2 == 80 and 40 * 3 == 120
w5 = TOTAL - 80 - (9 + 6 + 10)          # в неполной пятёрке взяты v₂, v₃, v₄, v₅
w1 = SUM - 9 - 6 - 10 - w5
assert (w5, w1) == (8, 7) and sum([w1, 9, 6, 10, w5][i % M] for i in range(N)) == 112
print('OK', ANS)
