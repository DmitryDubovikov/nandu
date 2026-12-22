# E06a: жетоны 2, 4, 5, 8, 11; опускают 3 или 4; сумма всех делится на 5.
from itertools import product
Z = (2, 4, 5, 8, 11)
good = {n: [p for p in product(Z, repeat=n) if sum(p) % 5 == 0] for n in (3, 4)}
print('N(3), N(4), N =', len(good[3]), len(good[4]), len(good[3]) + len(good[4]))
print('остатки чисел:', [(z, z % 5) for z in Z])
for t2 in Z:
    s = 2 + t2
    print((2, t2), 'сумма', s, 'остаток', s % 5, 'нужен', -s % 5, 'годится', [z for z in Z if (s + z) % 5 == 0])
for n in (3, 4):
    print('годится последних при любых первых, n =', n, {sum((sum(p) + z) % 5 == 0 for z in Z) for p in product(Z, repeat=n - 1)})
print('пример 4, 4, 11:', [z for z in Z if (19 + z) % 5 == 0])
print('ловушка наборы:', {n: len({tuple(sorted(p)) for p in good[n]}) for n in good},
      sum(len({tuple(sorted(p)) for p in good[n]}) for n in good))
print('ловушка только 4 жетона:', len(good[4]))
print('только 3 жетона:', len(good[3]))
print('ловушка все жетоны сами делятся на 5:', sum(all(z % 5 == 0 for z in p) for n in (3, 4) for p in product(Z, repeat=n)))
print('ловушка остаток последнего = остатку суммы остальных:',
      sum((sum(p[:-1]) - p[-1]) % 5 == 0 for n in (3, 4) for p in product(Z, repeat=n)))
