# Перебор «в лоб» для задачи T3-50-1 учебника Т3 (пять дней похода: сплав, переход, днёвка).
# Перебираются все 3^5 планов (каждому из дней 1..5 одно из трёх дел) и фильтруются по условию.
from itertools import product
from collections import Counter

DELA = ["С", "П", "Д"]  # сплав, пеший переход, днёвка


def days(s, d):
    return [i + 1 for i, x in enumerate(s) if x == d]


def no_adjacent(ds):
    return all(b - a >= 2 for a, b in zip(ds, ds[1:]))


def ok(s, check_adj=True):
    c = Counter(s)
    if c["С"] < 1 or c["П"] < 1 or c["Д"] != 1:
        return False
    return no_adjacent(days(s, "С")) if check_adj else True


ALL = list(product(DELA, repeat=5))
good = [s for s in ALL if ok(s)]
print("ответ N(планов) =", len(good))

# таблица «дней сплава | дней перехода | годится?»
for k in range(0, 5):
    print(f"  дней сплава {k}: планов {sum(1 for s in good if Counter(s)['С'] == k)}")

# миры
for k in (1, 2, 3):
    w = [s for s in good if Counter(s)["С"] == k]
    sets = sorted({tuple(days(s, "С")) for s in w})
    dn = Counter(tuple(days(s, "С")) for s in w)
    print(f"N({k} дн. сплава) = {len(w)}; наборов дней сплава {len(sets)}: {sets}; дней для днёвки при каждом наборе: {set(dn.values())}")

# группы списка пар (ранний | поздний), включая пустую группу раннего дня 4
pairs = sorted({tuple(days(s, "С")) for s in good if Counter(s)["С"] == 2})
print("группы пар по раннему дню:", {d: [p[1] for p in pairs if p[0] == d] for d in range(1, 5)})

# строки таблицы троек
triples = sorted({tuple(days(s, "С")) for s in good if Counter(s)["С"] == 3})
print("тройки:", triples)
print("  строка (1, 3):", [t for t in triples if t[:2] == (1, 3)])
print("  строка (1, 4 или 5):", [t for t in triples if t[0] == 1 and t[1] in (4, 5)])
print("  строка (2 или позже, ...):", [t for t in triples if t[0] >= 2])
# днёвка при тройке 1, 3, 5
print("  днёвка при тройке 1,3,5:", sorted({days(s, "Д")[0] for s in good if tuple(days(s, "С")) == (1, 3, 5)}))

# ловушки
print("ловушка: без запрета ->", sum(1 for s in ALL if ok(s, check_adj=False)))
# дни сплава различимы: каждый набор из k дней даёт k! порядков
from math import factorial
print("ловушка: дни сплава различимы ->", sum(factorial(Counter(s)["С"]) for s in good))
print("ловушка: потерян мир трёх дней сплава ->", sum(1 for s in good if Counter(s)["С"] != 3))
