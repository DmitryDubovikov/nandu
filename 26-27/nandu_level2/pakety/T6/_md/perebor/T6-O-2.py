# T6-O-2: подвеска, большие кружки 1 и 2, маленькие 3, 4, 5, 6 между ними, четыре цвета. Полный перебор 4^6.
from itertools import product
E = [(b, m) for b in (1, 2) for m in (3, 4, 5, 6)]
C = 'КСЗЖ'
allc = [dict(zip(range(1, 7), t)) for t in product(C, repeat=6)]
ok = [c for c in allc if all(c[u] != c[v] for u, v in E)]
same = [c for c in ok if c[1] == c[2]]; diff = [c for c in ok if c[1] != c[2]]
print('всего', len(allc), 'N =', len(ok))
for name, w in (('одного', same), ('разного', diff)):
    big = {(c[1], c[2]) for c in w}
    print(f'N(1 и 2 {name} цвета) = {len(big)} · {len(w) // len(big)} = {len(w)}')
assert len(same) + len(diff) == len(ok) == 516
print('строки списка: 1 2 | остаются каждому из 3, 4, 5, 6')
for a, d in list(product(C, repeat=2))[:6]:
    w = [c for c in ok if (c[1], c[2]) == (a, d)]
    rest = {tuple(x for x in C if any(c[m] == x for c in w)) for m in (3, 4, 5, 6)}
    assert len(rest) == 1
    r = rest.pop(); assert len(w) == len(r) ** 4
    print(a, d, '|', ', '.join(r))
