# T3pp-O-9: карточки Наи: перестановки 123456, третья цифра 1 или 2
from collections import Counter
from itertools import permutations
L = [''.join(p) for p in permutations('123456') if p[2] in '12']
m = Counter(s[2] for s in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 240
