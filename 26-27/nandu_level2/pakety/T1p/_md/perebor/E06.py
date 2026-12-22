from fractions import Fraction as F
res = []
for n in range(1, 100001):
    bread = F(2, 7) * n
    rest = n - bread
    buns = F(4, 5) * rest
    if bread + buns == 30: res.append((n, bread, rest, buns, rest - buns))
assert len(res) == 1
assert all(F(v).denominator == 1 for v in res[0])
assert F(5, 7) * F(4, 5) == F(4, 7) and F(2, 7) + F(4, 7) == F(6, 7) and 30 * F(7, 6) == 35 and 35 * F(4, 7) == 20
print('ok: вся мука, хлеб, остаток, булочки, не потрачено =', *map(int, res[0]))
