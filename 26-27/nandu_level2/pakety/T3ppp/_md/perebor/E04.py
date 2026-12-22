# E04: 14 одинаковых конфет, не меньше двух коробок, во всех коробках разное число конфет, порядок не важен.
from itertools import combinations
from collections import Counter

S = 14
sets = [s for k in range(1, S + 1) for s in combinations(range(1, S + 1), k) if sum(s) == S]
w = Counter(len(s) for s in sets)
print('по числу коробок (1 — вне условия):', dict(sorted(w.items())))
print('N =', len([s for s in sets if len(s) >= 2]))
for s in sets:
    print('  ', s)
print('1 + ... + k:', [sum(range(1, k + 1)) for k in range(2, 7)])


def parts(n, k, m=1):          # наборы из k чисел не меньше m, одинаковые разрешены
    if k == 0:
        return int(n == 0)
    return sum(parts(n - x, k - 1, x) for x in range(m, n + 1))


print('ловушки: без четырёх коробок =', w[2] + w[3], '; без набора 2, 3, 4, 5 =', w[2] + w[3] + w[4] - 1,
      '; одна коробка тоже =', len(sets),
      '; порядок важен =', 2 * w[2] + 6 * w[3] + 24 * w[4],
      '; одинаковые разрешены, коробок 2-4 =', sum(parts(S, k) for k in (2, 3, 4)),
      ', коробок сколько угодно от 2 =', sum(parts(S, k) for k in range(2, S + 1)))
