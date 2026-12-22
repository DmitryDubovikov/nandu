# T3ppp-O-8: десять горшков в ряд: 4 одинаковых кактуса, 3 одинаковые фиалки,
# 3 орхидеи разной высоты (1 < 2 < 3), слева направо каждая следующая выше
from itertools import permutations, product
rows = set()
for r in product('КФО', repeat=10):
    if r.count('К') != 4 or r.count('Ф') != 3:
        continue
    for p in permutations((1, 2, 3)):
        it = iter(p)
        row = tuple(next(it) if c == 'О' else c for c in r)
        h = [c for c in row if isinstance(c, int)]
        if h == sorted(h):
            rows.add(row)
first = sorted((tuple(i + 1 for i in range(10) if r[i] == 'Ф'),
                tuple(i + 1 for i in range(10) if isinstance(r[i], int)))
               for r in rows if r[:4] == ('К',) * 4)
print('кактусы на 1, 2, 3, 4: строк', len(first), 'первые пять:', first[:5])
print('мест для кактусов:', len({tuple(i for i in range(10) if r[i] == 'К') for r in rows}))
print('N =', len(rows))
