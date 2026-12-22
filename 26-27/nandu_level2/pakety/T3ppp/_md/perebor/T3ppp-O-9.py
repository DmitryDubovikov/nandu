# T3ppp-O-9: числа из цифр 5, 7, 8 (не обязательно все), сумма цифр 40, длина не задана
from itertools import product
total = 0
for n in range(1, 11):
    k = sum(sum(c) == 40 for c in product((5, 7, 8), repeat=n))
    print('цифр', n, 'суммы от', 5 * n, 'до', 8 * n, 'чисел', k)
    total += k
print('N =', total)
