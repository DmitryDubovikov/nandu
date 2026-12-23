"""Глава 3: развилка трёх троп. Полный перебор по условию: все (m, l, b, f) из 2..21."""
from itertools import product, combinations
from collections import Counter
D = range(2, 22)
sp, bez_povt = [], 0
for m, l, b, f in product(D, repeat=4):
    t = (m + l, m + b, m + f)
    v = (m, l, b, f, *t, sum(t))
    if all(x in D for x in v) and len(set(v)) == 8:
        sp.append(v)
miry = Counter(v[0] for v in sp)
nabory = sorted({(v[0], tuple(sorted(v[1:4]))) for v in sp})
print('ответ', len(sp), 'миры', dict(miry), 'наборы', nabory)
assert len(sp) == 18 and miry == {2: 12, 3: 6}
assert nabory == [(2, (3, 4, 7)), (2, (3, 4, 8)), (3, (2, 4, 6))]
# таблица границ
for m, naim, s in ((2, (3, 4, 5), 18), (3, (2, 4, 5), 20), (4, (2, 3, 5), 22), (5, (2, 3, 4), 24)):
    e = tuple([x for x in D if x != m][:3])
    assert e == naim and 3 * m + sum(e) == s
assert all(3 * m + sum([x for x in D if x != m][:3]) >= 24 for m in range(5, 22))
# списки троек с S ≤ 21
def troiki(m):
    return [e for e in combinations([x for x in D if x != m], 3) if 3 * m + sum(e) <= 21]
T = {m: troiki(m) for m in D}
assert T[2] == [(3,4,5),(3,4,6),(3,4,7),(3,4,8),(3,5,6),(3,5,7),(4,5,6)]
assert T[3] == [(2,4,5),(2,4,6)] and not any(T[m] for m in range(4, 22))
for m in (2, 3):
    for e in T[m]:
        t = [m + x for x in e]; v = [m, *e, *t, sum(t)]
        print(m, e, t, sum(t), 'повторы:', [x for x, n in Counter(v).items() if n > 1])
# ловушки
assert 3 * 4 + 2 + 3 + 4 == 21
print('без проверки повторов', 6 * sum(map(len, T.values())), '| только тройки', len(nabory))
assert 6 * sum(map(len, T.values())) == 54 and len(nabory) == 3
print('без приёма: расстановок чисел в кружках', 20*19*18*17, ', без порядков на концах', 20*(19*18*17//6))
