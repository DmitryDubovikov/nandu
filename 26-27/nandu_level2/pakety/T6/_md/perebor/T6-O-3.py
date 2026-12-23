"""T6-O-3: молекула, 8 кружков, 10 отрезков, 4 цвета — полный перебор 4^8 и каждый операнд."""
from itertools import product
C = 'КСЗЖ'
E = [(1,2),(2,3),(3,4),(4,1),(5,1),(5,2),(6,3),(6,4),(7,5),(8,3)]
full = [t for t in product(C, repeat=8) if all(t[a-1] != t[b-1] for a, b in E)]
sq = [t for t in product(C, repeat=4) if all(t[a-1] != t[b-1] for a, b in E[:4])]
free = lambda *ban: [x for x in C if x not in ban]
n5 = {len(free(t[0], t[1])) for t in sq}
n6 = {len(free(t[2], t[3])) for t in sq}
n8 = {len(free(t[2])) for t in sq}
n7 = {len(free(x)) for t in sq for x in free(t[0], t[1])}
print('N =', len(full), '| квадрат', len(sq), '| 5:', n5, '6:', n6, '7:', n7, '8:', n8)
assert all(len(s) == 1 for s in (n5, n6, n7, n8))
assert len(full) == len(sq) * min(n5) * min(n6) * min(n7) * min(n8)
for t in sq[:5]:
    print(', '.join(t), '|', ', '.join(free(t[0], t[1])), '|', ', '.join(free(t[2], t[3])), '|', ', '.join(free(t[2])))
