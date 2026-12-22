# T3pp-O-1: номера посылок: трёхзначные больше 584, все цифры разные
from collections import Counter
L = [n for n in range(585, 1000) if len(set(str(n))) == 3]
m = Counter('первая больше 5' if n >= 600 else 'начало %d' % (n // 10) for n in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 299
