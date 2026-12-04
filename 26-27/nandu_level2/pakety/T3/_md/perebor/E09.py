# Перебор «в лоб» к главе 9 учебника Т3: канапе Диего.
# Шесть мест на шпажке снизу вверх; на каждом месте оливка (О), помидорка (П) или кубик сыра (С).
# Кусочки одного вида одинаковые; у Диего по три кусочка каждого вида;
# оливок не больше, чем помидорок, и не больше, чем кубиков сыра.
# Перебираем все 3^6 = 729 слов из букв О, П, С и фильтруем по условиям.
from itertools import product, permutations

N_PLACES = 6
every = ["".join(w) for w in product("ОПС", repeat=N_PLACES)]

def cnt(w):
    return w.count("О"), w.count("П"), w.count("С")

def supply_ok(w):
    return all(x <= 3 for x in cnt(w))

def rel_ok(w):
    o, t, s = cnt(w)
    return o <= t and o <= s

def good(w):
    return supply_ok(w) and rel_ok(w)

G = [w for w in every if good(w)]
print("всех слов из О, П, С:", len(every))
print("ОТВЕТ N =", len(G))

print("\nстроки таблицы (оливок, помидорок, сыра): всего слов / годных; причина отказа")
for o in range(0, 4):
    for t in range(0, N_PLACES - o + 1):
        s = N_PLACES - o - t
        allw = [w for w in every if cnt(w) == (o, t, s)]
        gw = [w for w in allw if good(w)]
        why = []
        if s > 3: why.append("сыра больше трёх")
        if t > 3: why.append("помидорок больше трёх")
        if t < o: why.append("помидорок меньше, чем оливок")
        if s < o: why.append("сыра меньше, чем оливок")
        print(f"  оливок {o}, помидорок {t}, сыра {s}: {len(allw):3d} / {len(gw):3d}  {', '.join(why)}")

W = {}
for w in G:
    k = cnt(w)[:2]
    W[k] = W.get(k, 0) + 1
print("\nмиры N(оливок, помидорок):", dict(sorted(W.items())), "сумма", sum(W.values()))

# внутри миров
w03 = [w for w in G if cnt(w)[:2] == (0, 3)]
ordered = [p for p in permutations(range(6), 3)]
print("\nN(0 оливок, 3 помидорки) =", len(w03),
      "; упорядоченных троек мест 6·5·4 =", len(ordered),
      "; одна тройка мест даёт упорядоченных", len(list(permutations((0, 1, 2)))))
w12 = [w for w in G if cnt(w)[:2] == (1, 2)]
print("N(1 оливка, 2 помидорки) =", len(w12), "; мест для оливки =", len({w.index("О") for w in w12}))
pairs = sorted({tuple(j + 1 for j in range(6) if w[j] == "П") for w in w12 if w[0] == "О"})
print("  оливка на месте 1: пар мест помидорок", len(pairs), pairs)
print("  группы по нижней помидорке:", {b: sum(1 for q in pairs if q[0] == b) for b in range(2, 7)})
print("  при любом месте оливки пар:", {i + 1: sum(1 for w in w12 if w[i] == "О") for i in range(6)})
w13 = [w for w in G if cnt(w)[:2] == (1, 3)]
print("N(1 оливка, 3 помидорки) =", len(w13),
      "; при оливке на месте 1 пар мест сыра =", sum(1 for w in w13 if w[0] == "О"))
w22 = [w for w in G if cnt(w)[:2] == (2, 2)]
olpairs = {tuple(j + 1 for j in range(6) if w[j] == "О") for w in w22}
print("N(2 оливки, 2 помидорки) =", len(w22), "; пар мест оливок =", len(olpairs),
      "; группы по нижней оливке:", {b: sum(1 for q in olpairs if q[0] == b) for b in range(1, 7)},
      "; пар мест помидорок при оливках на 1, 2 =", sum(1 for w in w22 if w[:2] == "ОО"))

# миров по одному виду недостаточно: внутри такого мира число способов — не одно произведение
print("\nмиры по одному виду: какие числа второго вида встречаются внутри (m — свободных мест)")
names = "ОПС"
for i in range(3):
    j = (i + 1) % 3
    for k in range(0, 4):
        S = sorted({cnt(w)[j] for w in G if cnt(w)[i] == k})
        if not S:
            continue
        m = N_PLACES - k
        full = set(range(m + 1))
        one_product = len(S) <= 1 or (full - set(S)) <= {0, m} or set(S) in ({0, 1}, {m - 1, m})
        print(f"  {names[i]} = {k}: {names[j]} ∈ {S}, свободных мест {m}, "
              f"{'одно произведение (или все минус крайние)' if one_product else 'нужен разбор по второму виду'}")

# ловушки
print("\nловушки:")
t1 = [w for w in every if rel_ok(w)]
print("  забыть, что кусочков каждого вида только по три:", len(t1))
t2 = [w for w in every if supply_ok(w) and cnt(w)[0] < cnt(w)[1] and cnt(w)[0] < cnt(w)[2]]
print("  прочитать «не больше» как «меньше»:", len(t2))
print("  потерять мир без оливок:", len(G) - len(w03))
