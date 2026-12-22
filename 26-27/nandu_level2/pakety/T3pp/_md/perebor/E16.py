from itertools import product, combinations, permutations
from collections import Counter
W = [w for w in product('348', repeat=5)
     if w.count('3') >= 2 and w.count('4') >= 1 and w.count('8') >= 1]
print('N =', len(W))
print('по (3, 4, 8):', sorted(Counter(tuple(w.count(d) for d in '348') for w in W).items()))
pary = list(combinations(range(1, 6), 2))
print('группы пар мест:', [sum(p[0] == i for p in pary) for i in range(1, 5)], len(pary))
A = {w for w in W if w.count('4') == 2}
B = {w for w in W if w.count('8') == 2}
sw = {'3': '3', '4': '8', '8': '4'}
print('замена 4 <-> 8:', {tuple(sw[d] for d in w) for w in A} == B)
print('ловушка «ровно два раза»:', sum(w.count('3') == 2 for w in W))
# 3, 3, 4, 8 по местам, потом любая цифра на свободное место
t = 0
for p in pary:
    rest = [i for i in range(1, 6) if i not in p]
    t += len(list(permutations(rest, 2))) * 3
print('ловушка «любая на свободное место»:', t)
# две 4 (две 8) различимы, цифры 3 одинаковы
def two(x, z):
    return len({tuple({'x1': x + "'", 'x2': x + '"'}.get(e, e) for e in q)
                for q in permutations(['x1', 'x2', z, '3', '3'])})
print('ловушка «двумя порядками»:', two('4', '8'), two('8', '4'), 20 + two('4', '8') + two('8', '4'))
