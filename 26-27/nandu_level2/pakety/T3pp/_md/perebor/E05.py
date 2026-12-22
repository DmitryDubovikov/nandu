from itertools import combinations, permutations
def ub(n):
    s = str(n)
    return all(s[i] > s[i + 1] for i in range(len(s) - 1))
L = [n for n in range(1000, 8000) if ub(n)]
print('ответ:', len(L))
for d in range(1, 8):
    g = [n for n in L if n // 1000 == d]
    print('первая цифра', d, 'строк', len(g), g if d <= 5 else '')
sets = {frozenset(str(n)) for n in L}
print('наборов:', len(sets), '= C(8,4):', len(list(combinations(range(8), 4))))
print('N(выборов по одной):', len(list(permutations(range(8), 4))))
P = [''.join(p) for p in permutations('0123')]
print('N(порядков одного набора):', len(P))
for d in '0123':
    print(' первая', d, [p for p in P if p[0] == d])
print('ловушка, порядки не разделены:', len(list(permutations(range(8), 4))))
print('ловушка, без цифры 0:', sum('0' not in str(n) for n in L))
print('ловушка, без границы 8000:', sum(ub(n) for n in range(1000, 10000)))
