# T3ppp-O-10: пятизначные A из цифр 2, 3, 4, 5; у 2A цифр столько же, у 3A больше
from collections import Counter
from itertools import product
c = Counter(); good = []
for t in product('2345', repeat=5):
    a = int(''.join(t))
    if len(str(2 * a)) == 5 and len(str(3 * a)) > 5:
        c[t[0]] += 1; good.append(a)
print('миры по первой цифре:', dict(c), ' самое маленькое', min(good), ' самое большое', max(good))
for a in (22222, 25555, 32222, 35555, 42222, 45555, 52222, 55555):
    print(a, 2 * a, 3 * a, a in good)
print('N =', sum(c.values()))
