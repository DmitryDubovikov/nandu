# Перебор «в лоб» для примера главы 7 учебника Т3 (неделя космонавта, центрифуга не в дни подряд).
# Перебираются все 5^7 расписаний (каждому из дней 1..7 одно из пяти дел) и фильтруются по условию.
from itertools import product, combinations
from collections import Counter

DELA = ["Ц", "Б", "П", "М", "О"]  # центрифуга, барокамера, парашют, медосмотр, отдых
NEED = {"Ц": 3, "Б": 1, "П": 1, "М": 1, "О": 1}

def ok_counts(s):
    c = Counter(s)
    return all(c[d] == NEED[d] for d in DELA)

def cdays(s):
    return [i + 1 for i, d in enumerate(s) if d == "Ц"]

def no_adjacent(days):
    return all(b - a >= 2 for a, b in zip(days, days[1:]))

good = [s for s in product(DELA, repeat=7) if ok_counts(s) and no_adjacent(cdays(s))]
print("ответ N(расписаний) =", len(good))

triples = sorted({tuple(cdays(s)) for s in good})
print("N(троек дней для центрифуги) =", len(triples), triples)
by_first = Counter(t[0] for t in triples)
print("группы по 1-му дню:", {d: by_first.get(d, 0) for d in range(1, 8)})
by_first_second = Counter((t[0], t[1]) for t in triples)
print("строки (1-й, 2-й):", dict(sorted(by_first_second.items())))
# для каждой тройки — число расстановок остальных дел на четырёх свободных днях
rest = Counter(tuple(cdays(s)) for s in good)
print("N(расстановок остальных дел) по тройкам:", set(rest.values()))

# ловушки
allc = [s for s in product(DELA, repeat=7) if ok_counts(s)]
print("ловушка: без запрета ->", len(allc))
print("ловушка: дни центрифуги различимы (три разные тренировки) ->", len(good) * 6)
not_three_in_row = [s for s in allc if not (lambda d: d[2] - d[0] == 2)(cdays(s))]
print("ловушка: запрещены только три дня подряд ->", len(not_three_in_row))

# строки таблицы «ранний | средний | поздний | строк», включая пустые
rows = [(1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (2, 4), (2, 5), (2, 6), (2, 7), (3, 5), (3, 6), (3, 7)]
print("строки таблицы:", {r: sum(1 for t in triples if t[:2] == r) for r in rows})
print("ранний день >= 4:", sum(1 for t in triples if t[0] >= 4))
