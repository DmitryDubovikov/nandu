# Перебор «в лоб» к главе 12 учебника Т3: шесть ваз на подоконнике.
# Все 720 перестановок шести ваз по местам p1..p6, фильтр по трём условиям.
from itertools import permutations, combinations

VASES = ["красная", "белая", "синяя", "зелёная", "жёлтая", "фиолетовая"]


def pos(s, v):
    return s.index(v) + 1  # номер места 1..6


def adj(i, j):
    return abs(i - j) == 1


def ok(s):
    r, w, b, g = pos(s, "красная"), pos(s, "белая"), pos(s, "синяя"), pos(s, "зелёная")
    return r in (1, 6) and not adj(w, r) and not adj(b, g)


every = list(permutations(VASES))
good = [s for s in every if ok(s)]
print("всех перестановок:", len(every))
print("ОТВЕТ N =", len(good))

left = [s for s in good if pos(s, "красная") == 1]
right = [s for s in good if pos(s, "красная") == 6]
print("N(красная на p1) =", len(left))
print("N(красная на p6) =", len(right))

for wp in range(2, 7):
    sub = [s for s in left if pos(s, "белая") == wp]
    free = [p for p in range(2, 7) if p != wp]
    pairs = list(combinations(free, 2))
    near = [p for p in pairs if adj(*p)]
    far = [p for p in pairs if not adj(*p)]
    print(f"  белая на p{wp}: N = {len(sub)}; свободны {free}; рядом {near}; не рядом {far} ({len(far)})")

# отражение: чтение справа налево
refl = {tuple(reversed(s)) for s in left}
print("отражение мира p1 = мир p6:", refl == set(right))
ex = ("красная", "синяя", "белая", "жёлтая", "зелёная", "фиолетовая")
print("пример годится:", ok(ex), "| отражение:", tuple(reversed(ex)), "годится:", ok(tuple(reversed(ex))))

# ловушки
print("ловушка 1, только один мир:", len(left))
print("ловушка 2, во всех четырёх мирах по 16:", 2 * 4 * 16)
wrong_right = [s for s in every if pos(s, "красная") == 6 and pos(s, "белая") != 2
               and not adj(pos(s, "синяя"), pos(s, "зелёная"))]
print("ловушка 3, в мире p6 белая не на p2 (запрет списан):", len(left) + len(wrong_right),
      "(мир:", len(wrong_right), ")")
