# T3pp-O-7: коробки с тортами: четырёхзначные, делятся на 5, цифры разные
from collections import Counter
L = [n for n in range(1000, 10000, 5) if len(set(str(n))) == 4]
m = Counter(n % 10 for n in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 952
