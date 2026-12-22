# E10: пятизначные числа из цифр 1..4, ровно одна 4, соседние цифры разные
from itertools import product
from collections import Counter
diff = lambda t: all(x != z for x, z in zip(t, t[1:]))
P = [''.join(t) for t in product('1234', repeat=5)]
A = [t for t in P if t.count('4') == 1 and diff(t)]
W = {i: [t for t in A if t[i - 1] == '4'] for i in range(1, 6)}
print('ответ', len(A))
for i in W:
    print('N(4 на месте', i, ') =', len(W[i]))
for i in W:
    assert sorted(t[::-1] for t in W[i]) == W[6 - i]
print('симметрия 1-5, 2-4, 3-3 верна')
print('место 1, группы по месту 2:', dict(Counter(t[1] for t in W[1])))
print('место 2, группы по месту 1:', dict(Counter(t[0] for t in W[2])))
print('место 3, группы по местам 1 и 2:', dict(Counter(t[:2] for t in W[3])))
for i, pre in ((1, '412'), (1, '413'), (2, '141'), (2, '142'), (2, '143'), (3, '124'), (3, '134')):
    print(' список', pre, [t for t in W[i] if t.startswith(pre)])
print('ловушка без миров 4 и 5:', len(W[1]) + len(W[2]) + len(W[3]))
print('ловушка пять равных миров:', 5 * len(W[1]))
print('ловушка 4 на любых местах:', sum(diff(t) for t in P))
