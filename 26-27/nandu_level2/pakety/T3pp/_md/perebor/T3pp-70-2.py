from itertools import permutations
def ub(n):
    s = str(n)
    return all(a > b for a, b in zip(s, s[1:]))
L = [n for n in range(651, 100000) if ub(n)]
print('ответ:', len(L))
for k in (3, 4, 5):
    print('длина', k, ':', sum(len(str(n)) == k for n in L))
T = [n for n in L if n < 1000]
print('первые 6 и 5:', [n for n in T if n // 100 == 6])
for d in (7, 8, 9):
    print('первая', d, ':', sum(n // 100 == d for n in T))
    for e in range(d):
        g = [n for n in T if n // 10 == 10 * d + e]
        print('  место 2 =', e, 'строк', len(g), g)
v4 = len(list(permutations(range(10), 4)))
v5 = len(list(permutations(range(10), 5)))
p4 = [''.join(p) for p in permutations('0123')]
p5 = len(list(permutations(range(5))))
print('выборов по одной:', v4, v5, 'порядков:', len(p4), p5, 'частное:', v4 // len(p4), v5 // p5)
for d in '0123':
    print('  первая', d, [p for p in p4 if p[0] == d])
print('ловушка, без 651-654:', sum(n // 100 != 6 or n > 999 for n in L))
print('ловушка, без цифры 0:', sum('0' not in str(n) for n in L))
print('ловушка, порядки не разделены:', len(T) + v4 + v5)
