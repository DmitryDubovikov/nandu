"""Т5, глава 7: номера двух лодок из карточек 0-6. Полный перебор и сверка таблиц."""
from itertools import permutations, product

CARDS = range(7)


def ways(zero_first=False):
    """Все (красный, синий) как четвёрки карточек (r1, r2, b1, b2)."""
    for r1, r2, b1, b2 in permutations(CARDS, 4):
        if not zero_first and 0 in (r1, b1):
            continue
        if (10 * r1 + r2) % 5 == 0 and (10 * b1 + b2) % 2 == 1:
            yield r1, r2, b1, b2


W = list(ways())
print("N =", len(W), "| разных пар номеров:", len({(10*a+b, 10*p+q) for a, b, p, q in W}))

print("\nПары последних цифр: цифры на первых местах, сколько цифр, сколько способов")
for r2, b2 in product(sorted({w[1] for w in W}), sorted({w[3] for w in W})):
    g = [w for w in W if (w[1], w[3]) == (r2, b2)]
    first = sorted({w[0] for w in g} | {w[2] for w in g})
    print(r2, b2, first, len(first), len(g))

for r2 in (0, 5):
    print(f"\nN(красный кончается на {r2}) =", sum(w[1] == r2 for w in W), "; синий кончается на 1:")
    for r1 in CARDS:
        blue = sorted(10*w[2] + w[3] for w in W if w[0] == r1 and w[1] == r2 and w[3] == 1)
        if blue:
            print(10*r1 + r2, blue, len(blue))

n5 = sum(w[1] == 5 for w in W)
print("\nЛовушка «0 на первом месте»:", len(list(ways(True))))
print("Ловушка «5 дважды», 60 + 3*4*3:", len(W) - n5 + 3*4*3)
print("Ловушка «красный только на 5»:", n5)
