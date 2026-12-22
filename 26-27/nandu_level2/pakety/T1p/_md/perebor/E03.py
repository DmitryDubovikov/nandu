"""Глава 3: пирожки на ярмарке. Точная проверка данных, ответа и единственности."""
from fractions import Fraction as F
cena = F(10); vecher = cena * F(60, 100)
godnye = []
for n in range(1, 100001):
    if n % 6: continue  # n/2 и n/3 — целые
    d, v = n // 2, n // 3
    if d * cena + v * vecher == 840: godnye.append((n, d, v, n - d - v))
# и без требования целых частей уравнение даёт одно число
assert F(840) / (F(1, 2) * cena + F(1, 3) * vecher) == 120
assert vecher == 6 and godnye == [(120, 60, 40, 20)]
print('ok', 'всех 120, днём 60, вечером 40, раздали 20')
