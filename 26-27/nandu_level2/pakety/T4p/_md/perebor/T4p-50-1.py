"""T4p-50-1: 10 вагонов, в вагонах 6 и 7 едет 9 и 13; в любых четырёх подряд 50; всего 125.
Повтор нигде не предполагается: поезд строится только из условия на суммы четвёрок."""
from fractions import Fraction
from itertools import product

N, M, SUM, TOTAL, GIVEN = 10, 4, 50, 125, {6: 9, 7: 13}
ANS = [16, 9, 13, 12, 16, 9, 13, 12, 16, 9]


def fillings(given, total):
    """Все поезда из целых чисел 0…50: перебраны вагоны 1–3, остальные — только из «в четырёх подряд 50»."""
    for head in product(range(SUM + 1), repeat=M - 1):
        r = list(head)
        while len(r) < N:
            r.append(SUM - sum(r[-(M - 1):]))
        if min(r) >= 0 and (total is None or sum(r) == total) and all(r[n - 1] == g for n, g in given.items()):
            assert all(sum(r[i:i + M]) == SUM for i in range(N - M + 1))
            yield r


# 1. ряд подходит под всё условие, и решение одно
assert len(ANS) == N and sum(ANS) == TOTAL and all(ANS[n - 1] == g for n, g in GIVEN.items())
assert all(sum(ANS[i:i + M]) == SUM for i in range(N - M + 1))
assert list(fillings(GIVEN, TOTAL)) == [ANS]

# 2. без любого данного решений больше одного
for n in GIVEN:
    assert len(list(fillings({m: x for m, x in GIVEN.items() if m != n}, TOTAL))) > 1, n
assert len(list(fillings(GIVEN, None))) > 1
other = [ANS[0] + 1, ANS[1] - 1] + ANS[2:]      # без «в любых четырёх подряд 50»
assert sum(other) == TOTAL and all(other[n - 1] == x for n, x in GIVEN.items())


# 3. и среди дробных чисел решение одно: ранг системы равен 10, без любого данного он меньше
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
one = [[int(j == n - 1) for j in range(N)] for n in GIVEN] + [[1] * N]
assert rank(win + one) == N
assert all(rank(win + one[:i] + one[i + 1:]) == N - 1 for i in range(len(one)))

# 4. списки и промежуточные числа решения
v = dict(enumerate(ANS, 1))
assert len(win) - 1 == 6 and all(v[i + M] == v[i] for i in range(1, 7))
assert v[2] == v[6] == v[10] == 9 and v[3] == v[7] == 13
assert len(set(ANS[:M])) == M and min(GIVEN) > M
assert divmod(N, M) == (2, 2)
assert [sum(ANS[p - 1:q]) for p, q in ((1, 4), (5, 8), (9, 10))] == [50, 50, 25]
assert v[9] == v[5] == v[1] and v[10] == v[6] == v[2] and 50 * 2 + v[1] + v[2] == TOTAL
assert 100 + 9 == 109 and 125 - 109 == v[1] == 16
assert 16 + 9 + 13 == 38 and 50 - 38 == v[4] == 12

# 5. ловушки
assert SUM - 9 - 13 == v[1] + v[4] == 28
pairs = [r for r in fillings(GIVEN, None)]
assert len(pairs) == 29 and all(r[0] + r[3] == 28 for r in pairs)
assert 50 * 2 == 100 and 50 * 3 == 150 and 3 * M == 12
print('OK', ANS)
