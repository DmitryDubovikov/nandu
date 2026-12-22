# E02: четыре разные книги А, Б, В, Г раскладывают стопками в ряд слева направо.
# Пустых стопок нет, в стопке не больше трёх книг, порядок сверху вниз важен,
# книга А лежит в первой стопке слева.
# Перебор «в лоб»: каждой книге — (номер стопки 0..3, место в стопке 0..3),
# годятся только назначения, где стопки идут подряд с 0 и места в стопке подряд с 0.
from itertools import product
from collections import Counter

BOOKS = 'АБВГ'
cells = [(s, m) for s in range(4) for m in range(4)]


def arrangement(assign):
    """assign[i] = (стопка, место) книги i; вернуть кортеж стопок или None."""
    if len(set(assign)) < 4:
        return None
    stacks = {}
    for i, (s, m) in enumerate(assign):
        stacks.setdefault(s, {})[m] = BOOKS[i]
    if sorted(stacks) != list(range(len(stacks))):
        return None
    res = []
    for s in range(len(stacks)):
        places = stacks[s]
        if sorted(places) != list(range(len(places))):
            return None
        res.append(''.join(places[m] for m in range(len(places))))
    return tuple(res)


allarr = set()
for assign in product(cells, repeat=4):
    a = arrangement(assign)
    if a is not None:
        allarr.add(a)

good = [a for a in allarr if max(map(len, a)) <= 3 and 'А' in a[0]]
print('N(раскладок) =', len(good))

worlds = Counter(len(a[0]) for a in good)
for h in sorted(worlds):
    print(f'N(в первой стопке {h}) =', worlds[h])

# список наборов высот по группам (по высоте первой стопки)
heights = sorted({tuple(map(len, a)) for a in good})
groups = {}
for hs in heights:
    groups.setdefault(hs[0], []).append(hs)
for h in sorted(groups):
    print(f'высота первой {h}: наборов {len(groups[h])}:',
          '; '.join(' + '.join(map(str, hs)) for hs in groups[h]))

# расстановок книг при одном наборе высот — по мирам
for h in sorted(groups):
    for hs in groups[h]:
        n = sum(1 for a in good if tuple(map(len, a)) == hs)
        print(f'расстановок книг при наборе {hs}:', n)

# ловушки
top_only = sum(1 for a in good if a[0][0] == 'А')
no_ones = sum(1 for a in good if tuple(map(len, a)) != (1, 1, 1, 1))
once_per_world = sum(
    sum(1 for a in good if tuple(map(len, a)) == groups[h][0]) for h in groups)
print('ловушка «А только сверху»:', top_only)
print('ловушка «пропущен 1 + 1 + 1 + 1»:', no_ones)
print('ловушка «по одному набору на мир»:', once_per_world)
print('без условия на А (для сравнения):',
      sum(1 for a in allarr if max(map(len, a)) <= 3))
