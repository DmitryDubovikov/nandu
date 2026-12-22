# E11: на озеро по одной прилетают 10 птиц (У — утка, Г — гусь), после пятой запись 3 : 2, последняя 6 : 4;
# считаются дневники (запись уток : гусей после каждой птицы).
from itertools import product
from collections import Counter
def dnev(s):
    return tuple((s[:i].count('У'), s[:i].count('Г')) for i in range(1, len(s) + 1))
A = [''.join(p) for p in product('УГ', repeat=10)]
S = [s for s in A if dnev(s)[4] == (3, 2) and dnev(s)[9] == (6, 4)]
N = len({dnev(s) for s in S}); f = {s[:5] for s in S}; q = {s[5:] for s in S}
print('N =', N, 'части:', len(f), len(q)); assert N == 100 and len(f) == len(q) == 10 and f == q
assert Counter(s.index('Г') + 1 for s in f) == {1: 4, 2: 3, 3: 2, 4: 1}
T = {'ГГУУУ': '0:1 0:2 1:2 2:2 3:2', 'ГУГУУ': '0:1 1:1 1:2 2:2 3:2', 'ГУУГУ': '0:1 1:1 2:1 2:2 3:2', 'ГУУУГ': '0:1 1:1 2:1 3:1 3:2'}
assert set(T) == {s for s in f if s[0] == 'Г'}
for s, t in T.items(): assert ' '.join(f'{x}:{y}' for x, y in dnev(s)) == t, s
t1 = sum(1 for s in A if dnev(s)[9] == (6, 4)); print('ловушки:', t1, len(f) + len(q), len(f)); assert (t1, len(f) + len(q)) == (210, 20)
