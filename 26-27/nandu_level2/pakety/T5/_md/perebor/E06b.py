# E06b: на трёх дверях числа из 3, 5, 9, 15, 25; произведение — квадратное число.
from itertools import product
from math import isqrt
from collections import Counter
Z = (3, 5, 9, 15, 25)
def kv(n): return isqrt(n) ** 2 == n
def bez(n):
    r = []
    for p in (3, 5):
        e = 0
        while n % p == 0: n //= p; e += 1
        if e % 2: r.append(p)
    return r
vse = list(product(Z, repeat=3))
good = [p for p in vse if kv(p[0] * p[1] * p[2])]
print('всего троек', len(vse), 'N =', len(good))
def k(p): return sum(z in (3, 5, 15) for z in p)
miry = Counter(k(p) for p in good)
print('миры по числу дверей с 3, 5, 15:', {i: miry[i] for i in range(4)})
print('мир 2 по двери с 9/25:', Counter([i + 1 for i in range(3) if p[i] in (9, 25)][0] for p in good if k(p) == 2))
print('2.1:', [p for p in good if k(p) == 2 and p[0] in (9, 25)])
print('первый список:')
for d2 in (3, 5):
    for d3 in Z:
        n = 3 * d2 * d3; print((3, d2, d3), n, kv(n), isqrt(n), isqrt(n) + 1)
print('без пары:', {z: bez(z) for z in Z})
for a, b in product((3, 5, 15), repeat=2):
    print((a, b), 'без пары', bez(a * b), 'd3 из 3,5,15:', [z for z in (3, 5, 15) if kv(a * b * z)])
print('9*25*9 =', 9 * 25 * 9, isqrt(2025))
nab = {tuple(sorted(p)) for p in good}
print('ловушка наборы:', len(nab))
print('ловушка без 3·5·15:', miry[0] + miry[2])
print('ловушка без выбора двери:', miry[0] + miry[2] // 3 + miry[3])
print('всего наборов для проверки руками:', len({tuple(sorted(p)) for p in vse}))
