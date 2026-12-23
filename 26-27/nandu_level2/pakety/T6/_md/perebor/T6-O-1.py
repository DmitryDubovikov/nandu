# T6-O-1: карусель, шесть кружков по кругу, четыре цвета. Полный перебор 4^6.
from itertools import product
E = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)]
C = 'КСЗЖ'
allc = [dict(zip(range(1, 7), t)) for t in product(C, repeat=6)]
ok = [c for c in allc if all(c[u] != c[v] for u, v in E)]
print('всего', len(allc), 'N =', len(ok))
tot = 0
for k, name in ((1, 'один'), (2, 'два'), (3, 'три')):
    w = [c for c in ok if len({c[1], c[3], c[5]}) == k]
    odd = {(c[1], c[3], c[5]) for c in w}
    even = {sum((c[1], c[3], c[5]) == o for c in w) for o in odd}
    assert len(even) == 1
    e = even.pop(); assert len(odd) * e == len(w)
    tot += len(w)
    print(f'N({name} цвет(а) у 1, 3, 5) = {len(odd)} · {e} = {len(w)}')
assert tot == len(ok) == 732
print('строки списка: 1 3 5 | цветов у 2, 4, 6')
for o in list(product(C, repeat=3))[:7]:
    a = dict(zip((1, 3, 5), o))
    n = [len({c[m] for c in ok if all(c[i] == a[i] for i in a)}) for m in (2, 4, 6)]
    assert n[0] * n[1] * n[2] == sum(all(c[i] == a[i] for i in a) for c in ok)
    print(*o, '|', *n)
