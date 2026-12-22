# T3pp-O-10: флаг капитана: пятизначные из 1–7, цифры разные, из цифр 1 и 2 есть только одна
from itertools import permutations
L = [''.join(p) for p in permutations('1234567', 5) if ('1' in p) != ('2' in p)]
A = [s for s in L if '1' in s]
B = [s for s in L if '2' in s]
print('первые:', A[:4], [s.replace('1', '2') for s in A[:4]], 'миры:', len(A), len(B))
assert {s.replace('1', '2') for s in A} == set(B)
print('N =', len(L))
assert len(L) == 1200
