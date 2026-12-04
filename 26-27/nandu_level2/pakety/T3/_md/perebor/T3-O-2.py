# T3-O-2: пять разных колец на три стержня в ряд, на стержне 1..2 кольца, порядок снизу вверх важен.
# Перебор «в лоб»: каждое кольцо — на любой стержень (3^5), на каждом стержне — любой порядок колец; отбор по условиям.
from itertools import product, permutations
R = 'КОЖЗС'
seen = set()
for rod in product(range(3), repeat=5):
    groups = [[R[i] for i in range(5) if rod[i] == s] for s in range(3)]
    for p0 in permutations(groups[0]):
        for p1 in permutations(groups[1]):
            for p2 in permutations(groups[2]):
                seen.add((p0, p1, p2))
allc = len(seen)
good = [c for c in seen if all(1 <= len(s) <= 2 for s in c)]
print('всех раскладок без условий о числе колец:', allc)
print('ответ N(способов) =', len(good))

# строки таблицы: высоты (левый, средний, правый), левый 1..2, средний 1..2
heights = sorted({tuple(len(s) for s in c) for c in good})
print('годные наборы высот:', heights)
assert heights == [(1, 2, 2), (2, 1, 2), (2, 2, 1)]
bad = [(1, 1, 3)]
assert not any(tuple(len(s) for s in c) == (1, 1, 3) for c in good)   # строка «нет: на правом три»
per = {h: sum(1 for c in good if tuple(len(s) for s in c) == h) for h in heights}
print('расстановок колец при каждом наборе:', per)
assert set(per.values()) == {120}
first = len(heights) * 120
print('первая формула N(наборов высот) · N(расстановок колец по пяти местам) =', len(heights), '·', 120, '=', first)
assert first == len(good) == 360
print('OK')
