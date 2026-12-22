# E09: пятизначные числа из карточек 1..7 (по одной), средняя чётная, последняя 1 или 7
from itertools import permutations, product, combinations
from collections import Counter
D = range(1, 8)
ok = lambda t: t[2] % 2 == 0 and t[4] in (1, 7)
A = [t for t in permutations(D, 5) if ok(t)]
print('ответ', len(A))
print('N(средних цифр)', len({t[2] for t in A}), 'N(последних цифр)', len({t[4] for t in A}))
print('последние при каждой средней', {m: sorted({t[4] for t in A if t[2] == m}) for m in (2, 4, 6)})
print('заполнений мест 1, 2, 4 при каждой паре', Counter((t[2], t[4]) for t in A))
print('место 1 -> (средних, последних):',
      {d: (len([m for m in (2, 4, 6) if m != d]), len([z for z in (1, 7) if z != d])) for d in D})
G = [t for t in A if t[2] == 2 and t[4] == 1]
print('средняя 2, последняя 1: по месту 1', sorted(Counter(t[0] for t in G).items()))
for b in (4, 5, 6, 7):
    print(' место 1 = 3, место 2 =', b, 'место 4:', [t[3] for t in G if t[0] == 3 and t[1] == b])
print('ловушка слева направо', 7 * 6 * 3 * 4 * 2)
print('ловушка с повторами', sum(ok(t) for t in product(D, repeat=5)))
print('ловушка без порядка', sum(1 for m in (2, 4, 6) for z in (1, 7)
      for _ in combinations([d for d in D if d not in (m, z)], 3)))
