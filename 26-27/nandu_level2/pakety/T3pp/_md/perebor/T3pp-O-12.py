# T3pp-O-12: пропуск: первые две цифры — число, кратное 7; последние три нечётные и разные
from collections import Counter
L = [n for n in range(10000, 100000) if n // 1000 % 7 == 0 and set(str(n)[2:]) <= set('13579') and len(set(str(n)[2:])) == 3]
m = Counter(n // 1000 for n in L)
print('группы:', dict(m))
print('N =', len(L))
assert len(L) == 780
