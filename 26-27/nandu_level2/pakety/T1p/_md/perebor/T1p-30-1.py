from fractions import Fraction as F
# перебор числа всех открыток: города 1/6, животные 4/9, остальные (цветы) 35
sol = []
for n in range(1, 100001):
    t, z = F(n) / 6, F(n) * 4 / 9
    if t.denominator == z.denominator == 1 and n - t - z == 35:
        sol.append((n, int(t), int(z)))
assert sol == [(90, 15, 40)], sol
n, t, z = sol[0]
assert 1 - (F(1, 6) + F(4, 9)) == F(7, 18) and 35 * F(18, 7) == n
price = 60 * F(70, 100)
assert price == 42
s1, s2 = t * price, (z + 35) * 60
assert (s1, s2, s1 + s2) == (630, 4500, 5130)
print('ok', 'всего', n, 'с животными', z, 'заплатила', s1 + s2)
