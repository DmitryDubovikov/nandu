# T3ppp-O-2: восемь дней, значки солнце s, дождь r, туман f, ветер w; r = f, s = w + 2, порядок дней важен
from collections import Counter
from itertools import product
c, sostav = Counter(), {}
for t in product('srfw', repeat=8):
    s, r, f, w = (t.count(x) for x in 'srfw')
    if r == f and s == w + 2:
        c[r] += 1
        sostav.setdefault(r, set()).add((s, r, f, w))
# строки списка: r, f, осталось; годится, если остаток делится на s = w + 2 и w
for r in range(5):
    print('r =', r, 'осталось', 8 - 2 * r, 'записей', c[r], 'состав (s, r, f, w)', sostav.get(r))
assert sorted(c) == [0, 1, 2, 3]
print('N =', sum(c.values()))
