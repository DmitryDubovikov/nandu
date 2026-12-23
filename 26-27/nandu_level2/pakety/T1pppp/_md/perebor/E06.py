"""Глава 6, чай и кофе на пароме: полный перебор численностей четырёх групп с суммой 60."""
from fractions import Fraction as F
ALL = 60
sol, tolko = [], []
for k in range(ALL + 1):                      # только кофе
    for b in range(ALL + 1 - k):              # оба
        for t in range(ALL + 1 - k - b):      # только чай
            n = ALL - k - b - t               # ни одного
            if b == 7 and n == 3:
                if t + b == 3 * (k + b): sol.append((k, b, t, n))
                if t == 3 * k: tolko.append((k, b, t, n))
assert sol == [(9, 7, 41, 3)]
k, b, t, n = sol[0]
assert min(sol[0]) > 0
assert (k + b, t + b) == (16, 48)
x = k + b
assert (x - 7) + 7 + (3 * x - 7) + 3 == 60 and 4 * x - 4 == 60
# ловушки: x + 3x + 3 = 60 даёт не целое x; «только чай» втрое больше «только кофе» — решений нет
assert F(60 - 3, 4).denominator != 1
assert tolko == []
print('ok', 'кофе', k + b, 'чай', t + b, 'группы', sol[0])
