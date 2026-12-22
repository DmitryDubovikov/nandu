from itertools import permutations
L=sorted({int(''.join(p)) for p in permutations('1223')})
print(L, len(L), 'место 8:', L[7])
