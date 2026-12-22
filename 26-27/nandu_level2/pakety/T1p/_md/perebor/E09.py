"""Глава 9: клумба. Доли 1/4, 2/5, 1/5 и добавки 4, 5, 3; единственность целого до 100 000."""
from fractions import Fraction as F
D = [(F(1, 4), 4), (F(2, 5), 5), (F(1, 5), 3)]
ost = 1 - sum(d for d, _ in D)
assert ost == F(3, 20) and sum(k for _, k in D) == 12
R = [n for n in range(1, 100001) if sum(n * d + k for d, k in D) == n]
assert R == [80], R
доли = [80 * d for d, _ in D]
части = [80 * d + k for d, k in D]
assert all(v.denominator == 1 for v in доли + части) and 80 * ost == 12
assert доли == [20, 32, 16] and части == [24, 37, 19] and sum(части) == 80
print('ok: всего', R[0], 'тюльпаны, нарциссы, ирисы:', *части)
