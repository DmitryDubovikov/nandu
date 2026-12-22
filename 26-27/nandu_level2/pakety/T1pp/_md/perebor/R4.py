# R4: забор f м: красит 1/4, потом 1/3 остатка, потом 2/5 остатка; осталось 36 м.
from fractions import Fraction as F
def rows(f):
    r = [F(f)]
    for q in (F(1, 4), F(1, 3), F(2, 5)): r.append(r[-1] - r[-1] * q)
    return r
assert rows(1) == [1, F(3, 4), F(3, 4) * F(2, 3), F(3, 4) * F(2, 3) * F(3, 5)] and rows(1)[-1] == F(3, 10)
r = [f for f in range(1, 2001) if rows(f)[-1] == 36]
assert r == [120] and rows(120) == [120, 90, 60, 36] and 36 // 3 * 10 == 120
lov = 36 / (1 - F(1, 4) - F(1, 3) - F(2, 5))   # ловушка: все доли от всего забора
assert lov != 120
print('ok: R4 f =', r[0], [int(v) for v in rows(120)], 'ловушка «все доли от целого»', lov)
