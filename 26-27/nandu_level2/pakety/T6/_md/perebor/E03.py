"""Глава 3 Т6: семь кружков, восемь отрезков, три цвета. Полный перебор 3^7."""
from itertools import product
from collections import defaultdict
E = [(1,2),(2,3),(3,4),(4,1),(1,5),(2,5),(3,6),(6,7)]
def rasc(E, n=7):
    return [c for c in product('КСЗ', repeat=n) if all(c[a-1] != c[b-1] for a, b in E if max(a, b) <= n)]
R = rasc(E)
print('ответ', len(R), 'из', 3**7)
Q = rasc(E, 4)
print('квадрат', len(Q), '| 1=3:', sum(q[0]==q[2] for q in Q), '| 1≠3:', sum(q[0]!=q[2] for q in Q))
for same in (True, False):
    d = defaultdict(set)
    for q in Q:
        if (q[0]==q[2]) == same: d[q[0], q[2]].add((q[1], q[3]))
    print('1 и 3', 'одного' if same else 'разного', 'цвета: пар (1,3)', len(d), '| цветов у 2, у 4, пар (2,4):',
          {(len({x for x, _ in s}), len({y for _, y in s}), len(s)) for s in d.values()})
for k in (5, 6, 7):
    d = defaultdict(set)
    for r in R: d[r[:k-1]].add(r[k-1])
    print(f'цветов у {k} при каждой раскраске кружков до него:', {len(s) for s in d.values()})
def bez(*x): return [e for e in E if e not in x]
print('ловушка 5 без отрезка 2-5:', len(rasc(bez((2,5)))))
print('ловушка без отрезка 4-1: квадрат', len(rasc(bez((4,1)), 4)), 'всего', len(rasc(bez((4,1)))))
print('ловушка 7 соединён и с 3:', len(rasc(E + [(3,7)])))
