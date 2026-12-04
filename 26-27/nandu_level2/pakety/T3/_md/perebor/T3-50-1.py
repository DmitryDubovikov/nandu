# Перебор «в лоб» для задачи T3-50-1 учебника Т3 (суда у причала: катер, лодка, яхта у шести мест).
# Перебираются все 3^6 расстановок (у каждого из мест 1..6 одно из трёх судов) и фильтруются по условию.
from itertools import product
from collections import Counter
from math import factorial

SUDA = ["К", "Л", "Я"]  # катер, лодка, яхта
N_MEST = 6


def places(s, v):
    return tuple(i + 1 for i, x in enumerate(s) if x == v)


def no_adjacent(ps):
    return all(b - a >= 2 for a, b in zip(ps, ps[1:]))


def ok(s, check_adj=True):
    c = Counter(s)
    if c["К"] < 1 or c["Л"] < 1 or c["Я"] != 1:
        return False
    return no_adjacent(places(s, "К")) if check_adj else True


ALL = list(product(SUDA, repeat=N_MEST))
good = [s for s in ALL if ok(s)]
print("ответ N(расстановок) =", len(good))
assert len(good) == 82

# таблица «катеров | лодок | годится?»
by_k = {k: sum(1 for s in good if Counter(s)["К"] == k) for k in range(0, 6)}
print("расстановок по числу катеров:", by_k)
assert by_k == {0: 0, 1: 30, 2: 40, 3: 12, 4: 0, 5: 0}
# строка 4: ни одной четвёрки несоседних мест из шести (довод про пары 1-2, 3-4, 5-6)
from itertools import combinations
four = [q for q in combinations(range(1, 7), 4) if no_adjacent(q)]
print("четвёрок несоседних мест:", four)
assert four == []
# строка 5: пять катеров + яхта ⇒ лодок 0
assert not any(Counter(s)["К"] == 5 for s in good)

# миры: N(мест/пар/троек для катеров) и N(мест для яхты) при каждом наборе
expect = {1: (6, 5, 30), 2: (10, 4, 40), 3: (4, 3, 12)}
for k in (1, 2, 3):
    w = [s for s in good if Counter(s)["К"] == k]
    sets = sorted({places(s, "К") for s in w})
    yacht = Counter(places(s, "К") for s in w)
    print(f"N({k} катер.) = {len(w)}; наборов мест катеров {len(sets)}; мест для яхты при каждом наборе: {set(yacht.values())}")
    assert (len(sets), set(yacht.values()), len(w)) == (expect[k][0], {expect[k][1]}, expect[k][2])

# группы списка пар (левое | правое), включая пустые группы левых мест 5 и 6
pairs = sorted({places(s, "К") for s in good if Counter(s)["К"] == 2})
groups = {l: [p[1] for p in pairs if p[0] == l] for l in range(1, 7)}
print("группы пар по левому месту:", groups)
assert [len(groups[l]) for l in range(1, 7)] == [4, 3, 2, 1, 0, 0]
# пара 1, 3: свободны 2, 4, 5, 6
print("  яхта при паре 1,3:", sorted({places(s, "Я")[0] for s in good if places(s, "К") == (1, 3)}))

# строки таблицы троек
triples = sorted({places(s, "К") for s in good if Counter(s)["К"] == 3})
print("тройки:", triples)
rows = {
    "(1, 3)": [t for t in triples if t[:2] == (1, 3)],
    "(1, 4)": [t for t in triples if t[:2] == (1, 4)],
    "(1, 5 или 6)": [t for t in triples if t[0] == 1 and t[1] in (5, 6)],
    "(2, 4)": [t for t in triples if t[:2] == (2, 4)],
    "(2, 5 или 6)": [t for t in triples if t[0] == 2 and t[1] in (5, 6)],
    "(3 или правее, ...)": [t for t in triples if t[0] >= 3],
}
for r, v in rows.items():
    print(f"  строка {r}: {v}")
assert [len(v) for v in rows.values()] == [2, 1, 0, 1, 0, 0]
print("  яхта при тройке 1,3,5:", sorted({places(s, "Я")[0] for s in good if places(s, "К") == (1, 3, 5)}))

# ловушки
t1 = sum(1 for s in ALL if ok(s, check_adj=False))
print("ловушка: без запрета ->", t1,
      "; пар", sum(1 for q in combinations(range(1, 7), 2)), "; троек", sum(1 for q in combinations(range(1, 7), 3)),
      "; мир четырёх катеров", sum(1 for s in ALL if ok(s, check_adj=False) and Counter(s)["К"] == 4))
t2 = sum(factorial(Counter(s)["К"]) for s in good)
print("ловушка: катера различимы ->", t2)
t3 = sum(1 for s in good if Counter(s)["К"] != 3)
print("ловушка: потерян мир трёх катеров ->", t3)
assert (t1, t2, t3) == (180, 182, 70)
print("все проверки пройдены")
