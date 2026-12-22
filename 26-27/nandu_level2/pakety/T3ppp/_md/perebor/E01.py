# E01: код домофона из цифр 3, 4, 6 любой длины, сумма цифр 20.
from itertools import product
from collections import Counter
from math import factorial

worlds, sostav = Counter(), Counter()
vse_tri = dva_poryadka = 0
for L in range(1, 9):
    for s in product((3, 4, 6), repeat=L):
        if sum(s) != 20:
            continue
        worlds[L] += 1
        sostav[(L, ''.join(map(str, sorted(s))))] += 1
        vse_tri += len(set(s)) == 3
        dva_poryadka += 2 if s.count(4) == 2 else 1
print('N =', sum(worlds.values()), dict(worlds))
print('составы:', dict(sostav))
print('ловушки: только пять цифр =', worlds[5], '; есть все три цифры =', vse_tri,
      '; две 4 двумя порядками =', dva_poryadka)
