"""Глава 5: приют, большие/маленькие × чёрные/рыжие. Перебор всех таблиц на 50 собак."""
from fractions import Fraction as F
res = []
for bb in range(51):
    for br in range(51 - bb):
        for sb in range(51 - bb - br):
            sr = 50 - bb - br - sb
            if bb == 12 and br == F(2, 3) * (bb + br) and bb == F(3, 5) * (bb + sb):
                res.append((bb, br, sb, sr))
assert res == [(12, 24, 8, 6)], res
bb, br, sb, sr = res[0]
assert F(12) * 3 == bb + br == 36 and F(12) * F(5, 3) == bb + sb == 20 and br + sr == 30
print('ok: больших', bb + br, 'маленьких рыжих', sr)
