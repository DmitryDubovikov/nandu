# R1: завтрак ровно за 9 песо и путь ровно 10 км; группа — завтрак, строки — пути.
from itertools import product
z = [(d, f) for d, f in product((2, 3, 5), (4, 5, 6, 7)) if d + f == 9]
p = [(a, b) for a, b in product((3, 4, 5, 6), (4, 5, 6, 7)) if a + b == 10]
assert z == [(2, 7), (3, 6), (5, 4)]
assert p == [(3, 7), (4, 6), (5, 5), (6, 4)]
vse = [(d, f, a, b) for d, f, a, b in product((2, 3, 5), (4, 5, 6, 7), (3, 4, 5, 6), (4, 5, 6, 7))
       if d + f == 9 and a + b == 10]
groups = [sum(1 for v in vse if v[:2] == x) for x in z]
assert groups == [4, 4, 4]
print("N =", len(vse), "группы", groups); assert len(vse) == 12
