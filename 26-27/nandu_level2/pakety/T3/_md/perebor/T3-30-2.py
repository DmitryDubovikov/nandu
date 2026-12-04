# T3-30-2: парад в цирке — слоны Тото и Бимбо, лев, зебра, медведь идут колонной.
# Слоны подряд (впереди любой из двух), лев где-то впереди зебры.
# Перебор всех 120 порядков пяти зверей прямо по условию.
from itertools import permutations
from collections import Counter

ZVERI = ["Тото", "Бимбо", "лев", "зебра", "медведь"]
SLONY = {"Тото", "Бимбо"}


def slony_podryad(p):
    return abs(p.index("Тото") - p.index("Бимбо")) == 1


def lev_vperedi(p):
    return p.index("лев") < p.index("зебра")


def blocks(p):
    out = []
    for x in p:
        v = "слоны" if x in SLONY else x
        if not (out and out[-1] == "слоны" and v == "слоны"):
            out.append(v)
    return tuple(out)


good = [p for p in permutations(ZVERI) if slony_podryad(p) and lev_vperedi(p)]
print("ответ N(колонн):", len(good))

# рамка главы 6: группы = порядки блоков, в каждой столько строк, сколько порядков слонов
gr = Counter(blocks(p) for p in good)
print("N(порядков блоков):", len(gr), "| длины групп:", set(gr.values()))
for b in [("слоны", "лев", "зебра", "медведь"), ("слоны", "лев", "медведь", "зебра")]:
    print("  группа", b, "->", [p for p in good if blocks(p) == b])

# раздел 1.1: места льва и зебры в ряду из четырёх блоков (номера 1..4)
mesta = Counter((b.index("лев") + 1, b.index("зебра") + 1) for b in gr)
print("N(мест для льва и зебры):", len(mesta))
for l in range(1, 5):
    print("  лев на месте", l, "-> места зебры", sorted(z for (ll, z) in mesta if ll == l))

# раздел 1.2: при каждых местах льва и зебры — порядки блока слонов и медведя
po = Counter((b.index("лев"), b.index("зебра")) for b in gr)
print("порядков блока слонов и медведя при каждых местах льва и зебры:", set(po.values()))

# раздел 2: порядки слонов внутри блока
print("N(порядков слонов в блоке):", len({tuple(x for x in p if x in SLONY) for p in good}))

# ловушки
print("ловушка: без порядка слонов внутри блока:", len(gr))
print("ловушка: лев и зебра в любом порядке:",
      sum(1 for p in permutations(ZVERI) if slony_podryad(p)))
print("ловушка: слоны на любых местах (не подряд):",
      sum(1 for p in permutations(ZVERI) if lev_vperedi(p)))
print("контроль: без условий", len(list(permutations(ZVERI))))
