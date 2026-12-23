"""T1pppp-30-1 «праздник талантов»: полный перебор численностей четырёх групп (только песня, оба, только танец, ни одного)."""
from fractions import Fraction as F
VSEGO = 200
r = []
for p in range(VSEGO + 1):
    for b in range(VSEGO + 1 - p):
        for t in range(VSEGO + 1 - p - b):
            n = VSEGO - p - b - t
            if n == 0 and p + b == F(70, 100) * VSEGO and b == F(1, 5) * (p + b):
                r.append((p, b, t, n))
assert r == [(112, 28, 60, 0)], r
p, b, t, n = r[0]
assert (b, b + t, p + t) == (28, 88, 172)
assert p + b == 140 and VSEGO - (p + b) == t == 60
assert F(1, 5) * VSEGO == 40           # ловушка: 1/5 от всех участников
print('ok T1pppp-30-1: оба', b, '; танец', b + t, '; только один конкурс', p + t, '; решений', len(r))
