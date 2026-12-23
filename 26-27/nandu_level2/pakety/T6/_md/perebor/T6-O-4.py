"""T6-O-4: бабочка, 7 кружков, 12 стежков, 5 цветов — полный перебор 5^7 и каждый операнд."""
from itertools import product
C = 'КСЗЖФ'
E = [(1,2),(2,3),(1,3),(4,5),(5,6),(4,6)] + [(7,i) for i in range(1, 7)]
ok = lambda t, es: all(t[a-1] != t[b-1] for a, b in es)
full = [t for t in product(C, repeat=7) if ok(t, E)]
rest = {x: sum(ok(t, E[:6]) for t in product([y for y in C if y != x], repeat=6)) for x in C}
print('N =', len(full), '| цветов для 7:', len(C), '| раскрасок 1–6 четырьмя цветами:', rest)
assert len(set(rest.values())) == 1 and len(full) == len(C) * rest['К']
for x in C:
    w = [t for t in full if t[6] == x]
    assert len(w) == rest[x]
    left = [y for y in C if any(y in t[:6] for t in w)]
    print(x, '|', ', '.join(left), '|', len(left))
