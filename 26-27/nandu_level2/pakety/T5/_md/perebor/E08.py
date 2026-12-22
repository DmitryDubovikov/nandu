"""Т5, глава 8: номера на футболках. Полный перебор всех номеров, без остатков в отборе."""
from collections import defaultdict
from itertools import product

B1, B2, B3, B4 = (2, 5, 6, 8, 9), (7,), (1, 3, 4, 7), (0, 1, 2, 4, 5, 8)
vse = [1000 * p + 100 * q + 10 * r + s for p, q, r, s in product(B1, B2, B3, B4)]
assert len(vse) == len(set(vse))
good = [n for n in vse if n % 3 == 0]
print("всего номеров", len(vse), "| ОТВЕТ: делятся на 3 —", len(good))

print("\nначало списка 271_:")
for n in vse:
    if n // 10 == 271:
        print(n, sum(map(int, str(n))), "да" if n % 3 == 0 else "нет")

print("\nцифры по остаткам 0 | 1 | 2:")
for i, b in enumerate((B1, B2, B3, B4), 1):
    print("место", i, [[d for d in b if d % 3 == t] for t in range(3)])

miry = defaultdict(list)
for n in good:
    miry[tuple(int(z) % 3 for z in str(n))].append(n)
print("\nмиры (из годных номеров):")
for z in sorted(miry):
    print(z, "сумма", sum(z), "номеров", len(miry[z]))
    gr = defaultdict(list)
    for n in miry[z]:
        gr[n // 10].append(n)
    for g in sorted(gr):
        print("   ", g, gr[g])

print("\nловушки:")
print("без 7 на месте 2:", sum((n // 1000 + n // 10 % 10 + n % 10) % 3 == 0 for n in vse))
print("треть всех:", len(vse) // 3)
print("последняя цифра делится на 3:", sum(n % 10 % 3 == 0 for n in vse))
