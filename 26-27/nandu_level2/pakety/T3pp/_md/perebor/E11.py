from itertools import permutations, combinations
from collections import Counter
nums = sorted({''.join(p) for p in permutations('0335555') if p[0] != '0'})
print('ответ', len(nums))
print('по месту 0:', sorted(Counter(n.index('0') + 1 for n in nums).items()))
w = [n for n in nums if n[1] == '0']
print('0 на месте 2, по месту левой 3:', sorted(Counter(n.index('3') + 1 for n in w).items()), 'всего', len(w))
print('0 на месте 2, 3 на месте 1:', [n for n in w if n[0] == '3'])
print('ловушка: 0 и на месте 1 —', len(set(permutations('0335555'))))
print('ловушка: пары мест с порядком —', sum(1 for z in range(2, 8) for _ in permutations([m for m in range(1, 8) if m != z], 2)))
print('ловушка: места 3 из всех семи —', sum(1 for z in range(2, 8) for _ in combinations(range(1, 8), 2)))
