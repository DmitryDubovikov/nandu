# E17: коробки 2, 3, 5, 10 кг, вместе 54 кг, каждой хотя бы одна, по 5 кг меньше 4.
from collections import Counter


def ways(lo=1, max5=3):
    return [(a, b, d, e) for a in range(lo, 28) for b in range(lo, 19) for d in range(lo, max5 + 1)
            for e in range(lo, 6) if 2 * a + 3 * b + 5 * d + 10 * e == 54]


W = ways()
print('N =', len(W))
print('миры по лишним 5 кг:', sorted(Counter(x[2] - 1 for x in W).items()))
for d in range(3):
    print('лишних 5 кг', d, {e: sorted((b - 1, a - 1) for a, b, dd, ee in W if dd - 1 == d and ee - 1 == e)
                              for e in range(4)})
print('ловушка «лишних 5 кг не больше 3»:', len(ways(max5=4)))
print('ловушка «меньше 4 забыто»:', len(ways(max5=10)))
print('ловушка «коробок какого-то вида может не быть»:', len(ways(lo=0)))
