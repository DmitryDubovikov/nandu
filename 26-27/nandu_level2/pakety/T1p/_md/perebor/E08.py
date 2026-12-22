from fractions import Fraction as F
sol = []
for n in range(1, 100001):
    d = n * F(1, 4)
    if d.denominator == 1 and d + 84 == (n + 84) * F(3, 5):
        assert (n + 84) % 5 == 0
        sol.append((int(n - d), int(d), n, int(d) + 84, n + 84))
assert sol == [(72, 24, 96, 108, 180)], sol
print('ok: взрослых 72, детей 24 (всего 96); после станции детей 108 из 180')
