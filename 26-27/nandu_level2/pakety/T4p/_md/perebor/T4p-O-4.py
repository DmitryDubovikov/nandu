"""T4p-O-4: 30 пластинок, сумма любых семи подряд 50; 10 + 11 + 12 → 23, 15 → 4, 20 → 9, 28 → 6; спрошена пластинка 30.
Повтор нигде не предполагается: ряд строится только из условия на суммы семёрок."""
from fractions import Fraction
from itertools import product

N, M, SUM, GIVEN, TRIO, TS, ASK = 30, 7, 50, {15: 4, 20: 9, 28: 6}, (10, 11, 12), 23, 30


def ok(r):
    return (all(sum(r[i:i + M]) == SUM for i in range(N - M + 1)) and all(r[n - 1] == x for n, x in GIVEN.items())
            and sum(r[n - 1] for n in TRIO) == TS)


# 1. перебор: числа пластинок 1–6 от 0 до 12, остальные — только из «сумма семи подряд 50»
answers, rows = set(), 0
for start in product(range(13), repeat=6):
    r = list(start)
    while len(r) < 15:
        r.append(SUM - sum(r[-6:]))
    if r[14] != GIVEN[15]:
        continue
    while len(r) < N:
        r.append(SUM - sum(r[-6:]))
    if ok(r):
        rows += 1
        answers.add(r[ASK - 1])
        assert all(r[i + 7] == r[i] for i in range(N - 7))        # вывод первой формулы
assert rows > 0 and len(answers) == 1, answers

# 2. среди любых (и дробных, и отрицательных) чисел: v₃₀ выражается через данные, ответ один
eqs = [[int(i <= j < i + M) for j in range(N)] + [SUM] for i in range(N - M + 1)]
eqs += [[int(j == n - 1) for j in range(N)] + [x] for n, x in GIVEN.items()] + [[int(j + 1 in TRIO) for j in range(N)] + [TS]]


def solve(eqs):
    A, piv = [[Fraction(x) for x in e] for e in eqs], []
    for c in range(N):
        p = next((i for i in range(len(piv), len(A)) if A[i][c]), None)
        if p is None:
            continue
        q = len(piv)
        A[q], A[p] = A[p], A[q]
        A[q] = [x / A[q][c] for x in A[q]]
        for i in range(len(A)):
            if i != q and A[i][c]:
                A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[q])]
        piv.append(c)
    assert all(any(row[:N]) or row[N] == 0 for row in A)          # данные не противоречат друг другу
    row = next((A[i] for i, c in enumerate(piv) if c == ASK - 1), None)
    return row[N] if row and sum(map(bool, row[:N])) == 1 else None


assert solve(eqs) == next(iter(answers))
# каждое данное нужно: без любого из четырёх ответ не определён
for d in range(len(eqs) - 4, len(eqs)):
    assert solve(eqs[:d] + eqs[d + 1:]) is None

# 3. таблица «Выпиши по порядку» и разность соседних семёрок
tab = {1: [1, 2, 3, 4, 5, 6, 7], 2: [2, 3, 4, 5, 6, 7, 8], 3: [3, 4, 5, 6, 7, 8, 9]}
for i, t in tab.items():
    assert [j + 1 for j in range(N) if eqs[i - 1][j]] == t
for i in range(N - M):
    d = [b - a for a, b in zip(eqs[i], eqs[i + 1])]
    assert d == [-1 if j == i else 1 if j == i + M else 0 for j in range(N)] + [0]
print('OK, ответ: на пластинке 30 стоит', *answers, '· годных рядов в переборе', rows)
