# E15: открытки по 10, марки по 3, наклейки по 2, потрачено ровно 50, какого-то вида может не быть.
from collections import Counter

W = [(p, s, n) for p in range(6) for s in range(17) for n in range(26) if 10 * p + 3 * s + 2 * n == 50]
print('N =', len(W))
print('миры по открыткам:', sorted(Counter(x[0] for x in W).items()))
print('значения s:', {p: [x[1] for x in W if x[0] == p] for p in range(6)})
print('ловушка «остаток не делится на 2, а посчитан»:', sum(1 for p in range(6) for s in range(17) if 10 * p + 3 * s <= 50))
print('ловушка «куплены все три вида»:', sum(1 for x in W if min(x) >= 1))
print('ловушка «чётные s с 2, без s = 0»:', sum(1 for x in W if x[1] >= 1))
