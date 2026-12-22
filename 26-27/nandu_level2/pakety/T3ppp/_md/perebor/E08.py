# E08 (глава 8 учебника Т3‴): код из пяти цифр без 0, сумма цифр 9. Полный перебор всех 100000 кодов.
from itertools import product, combinations, permutations

allc = [t for t in product(range(10), repeat=5) if sum(t) == 9]
good = [t for t in allc if 0 not in t]
print('N(кодов) =', len(good)); assert len(good) == 70

# список по порядку: первые три цифры 1
first = [t for t in allc if t[:3] == (1, 1, 1) and t[3] >= 1]
assert first == [(1, 1, 1, k, 6 - k) for k in range(1, 7)]
print('первая группа:', first)
lens = [sum(t[:3] == (1, 1, c) for t in good) for c in range(1, 7)]
print('длины групп по третьей цифре при первых двух 1:', lens); assert lens == [5, 4, 3, 2, 1, 0]
assert max(map(max, good)) == 5
print('наибольшая цифра:', 5)

def gaps(t):
    return tuple(sum(t[:i]) for i in range(1, 5))
G = {gaps(t): t for t in good}
assert len(G) == 70 and set(G) == set(combinations(range(1, 9), 4))
print('промежутки 2, 3, 5, 8 ->', G[(2, 3, 5, 8)]); assert G[(2, 3, 5, 8)] == (2, 1, 2, 3, 1)
print('код 11133 -> промежутки', gaps((1, 1, 1, 3, 3)))

five = len(list(combinations(range(1, 9), 5)))
ordered = len(list(permutations(range(1, 9), 4)))
print('ловушки: пять перегородок =', five, '; без деления =', ordered, '; с цифрой 0 =', len(allc))
assert (five, ordered, len(allc)) == (56, 1680, 715) and ordered // 70 == 24
