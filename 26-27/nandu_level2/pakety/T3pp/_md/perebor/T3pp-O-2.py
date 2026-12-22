# T3pp-O-2: таблички художника: числа меньше 100000 из цифр 3 и 8, считаются цифры
from collections import Counter
L = [n for n in range(1, 100000) if set(str(n)) <= set('38')]
m = Counter(len(str(n)) for n in L)
print('цифр:', sum(len(str(n)) for n in L))
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 62
