"""Глава 6: подвеска 1 + 2 + 4, сумма 754. Перебор прямо по условию."""
from fractions import Fraction as F
S = 754
# места: t — верхний, l, r — средний ряд, ll, lr, rl, rr — нижний
sp = []
for t in range(1, S):
    for l in range(1, S):
        if t != 2 * l: continue
        for r in range(1, S):
            if 3 * t != r: continue
            for ll in range(1, S):
                if 3 * l != ll: continue
                for lr in range(1, S):
                    if 4 * l != lr: continue
                    for rl in range(1, S):
                        if 3 * r != rl: continue
                        rr = S - t - l - r - ll - lr - rl
                        if rr > 0 and rr == 4 * r: sp.append((t, l, r, ll, lr, rl, rr))
print('целые решения:', sp)
assert sp == [(26, 13, 78, 39, 52, 234, 312)]


def vesa(l):          # все веса по весу левого среднего; связи условия определяют их однозначно
    t = 2 * l; r = 3 * t
    return t, l, r, 3 * l, 4 * l, 3 * r, 4 * r


k = vesa(1); print('кратные x:', k, 'сумма', sum(k))
assert k == (2, 1, 6, 3, 4, 18, 24) and sum(k) == 58 and min(k) == 1
assert F(S, 58) == 13                     # единственно и среди дробных весов
godny = [x for x in range(1, S + 1) if sum(vesa(x)) == S]
assert godny == [13]
assert 1 + 3 + 4 == 8 and 6 + 18 + 24 == 48 == 6 * 8 and 13 + 39 + 52 == 104 and 78 + 234 + 312 == 624
assert 26 + 104 + 624 == S
# ловушки
v = vesa(F(1, 2)); print('x наверху:', *v, 'сумма', sum(v), 'x =', F(S) / sum(v))
assert v[0] == 1 and v[1] == F(1, 2) and v[3] == F(3, 2) and F(S) / sum(v) == 26
o = 1 + 2 * (1 + 3 + 4) + 3 * (1 + 3 + 4); p = 2 + 8 + (6 + 3 + 4)
print('обратное чтение:', o, S % o, '| 3x и 4x справа:', p, S % p)
assert o == 41 and S % o and p == 23 and S % p
print('проб целого x с суммой не больше 754:', S // 58)
