# Перебор «в лоб» ко второму примеру главы 12 учебника Т3: пуговицы на пальто.
# Все 3^5 = 243 раскраски пяти мест (золотая З, серебряная С, чёрная Ч), фильтр по условиям;
# затем проверка симметрии «обмен золотых и серебряных» (З <-> С, Ч на месте).
from itertools import product, combinations

PLACES = range(1, 6)
every = list(product("ЗСЧ", repeat=5))


def cnt(s, x):
    return s.count(x)


def no_adjacent(s, x):
    return all(not (s[i] == x and s[i + 1] == x) for i in range(4))


def ok(s):
    return (cnt(s, "З") in (1, 2) and cnt(s, "С") in (1, 2)
            and no_adjacent(s, "З") and no_adjacent(s, "С"))


SW = {"З": "С", "С": "З", "Ч": "Ч"}


def swap(s):
    return tuple(SW[x] for x in s)


good = [s for s in every if ok(s)]
print("всех раскрасок:", len(every))
print("ОТВЕТ N =", len(good))

print("миры (золотых, серебряных, чёрных): число расстановок")
W = {}
for g in (1, 2):
    for sv in (1, 2):
        W[(g, sv)] = {s for s in good if cnt(s, "З") == g and cnt(s, "С") == sv}
        print(f"  ({g}, {sv}, {5 - g - sv}): {len(W[(g, sv)])}")
print("сумма миров =", sum(len(w) for w in W.values()),
      "| совпадает с ответом:", sum(len(w) for w in W.values()) == len(good))

# несоседние пары мест по верхнему месту
pairs = [(a, b) for a, b in combinations(PLACES, 2) if b - a >= 2]
print("несоседние пары мест:", pairs, "-> всего", len(pairs))
for a in range(1, 5):
    grp = [p for p in pairs if p[0] == a]
    print(f"  верхнее место {a}: {grp} -> {len(grp)}")

# мир (1, 2): пара серебряных · место золотой
print("мир (1,2) = 6 · 3:", len(pairs) * 3 == len(W[(1, 2)]))

# мир (2, 2): для каждой пары золотых — несоседние пары серебряных среди свободных мест
print("мир (2,2) по парам золотых:")
tot = 0
for p in pairs:
    free = [x for x in PLACES if x not in p]
    sp = [(a, b) for a, b in combinations(free, 2) if b - a >= 2]
    real = len([s for s in W[(2, 2)] if s[p[0] - 1] == "З" and s[p[1] - 1] == "З"])
    print(f"  золотые {p}: свободны {free}, пары серебряных {sp} -> {len(sp)} (перебор: {real})")
    tot += len(sp)
print("  сумма =", tot, "| совпадает:", tot == len(W[(2, 2)]))

# симметрия
print("обмен не меняет условие:", all(ok(s) == ok(swap(s)) for s in every))
img12 = {swap(s) for s in W[(1, 2)]}
img21 = {swap(s) for s in W[(2, 1)]}
print("обмен переводит мир (1,2) в мир (2,1) взаимно-однозначно:",
      img12 == W[(2, 1)] and len(img12) == len(W[(1, 2)]) and img21 == W[(1, 2)])
print("обмен переводит мир (1,1) в себя:", {swap(s) for s in W[(1, 1)]} == W[(1, 1)])
print("обмен переводит мир (2,2) в себя:", {swap(s) for s in W[(2, 2)]} == W[(2, 2)])

ex = tuple("СЧЗСЧ")
print("пример рамки:", "".join(ex), "годится:", ok(ex), "->", "".join(swap(ex)),
      "годится:", ok(swap(ex)), "золотых/серебряных:", cnt(swap(ex), "З"), cnt(swap(ex), "С"),
      "-> второй обмен:", "".join(swap(swap(ex))))
ex11 = tuple("ЗСЧЧЧ")
print("расстановка мира (1,1):", "".join(ex11), "->", "".join(swap(ex11)), "годится:", ok(swap(ex11)))

# ловушки
n = {k: len(v) for k, v in W.items()}
print("ловушка 1, забыть мир (2,1):", n[(1, 1)] + n[(1, 2)] + n[(2, 2)])
no_adj_rule = [s for s in every if cnt(s, "З") in (1, 2) and cnt(s, "С") in (1, 2)]
print("ловушка 2, без условия «не рядом»:", len(no_adj_rule))
print("ловушка 3, удвоить и мир (2,2):", n[(1, 1)] + n[(1, 2)] + n[(2, 1)] + 2 * n[(2, 2)])
