# Перебор «в лоб» к главе 10 учебника Т3: корзина для пикника.
# Все наборы пяти разных предметов из девяти (порядок не важен), фильтр — хотя бы по одному каждого вида.
from itertools import combinations

FR = ["яблоко", "груша"]
SW = ["сыр", "ветчина", "курица", "тунец", "яйцо"]
DR = ["сок", "лимонад"]
ALL = FR + SW + DR
KIND = {**{x: "фрукт" for x in FR}, **{x: "бутерброд" for x in SW}, **{x: "напиток" for x in DR}}

every = list(combinations(ALL, 5))
def cnt(s, kind):
    return sum(1 for x in s if KIND[x] == kind)

good = [s for s in every if all(cnt(s, k) >= 1 for k in ("фрукт", "бутерброд", "напиток"))]
print("всех наборов без условия C(9, 5):", len(every))

# таблица рамки: может ли нарушиться каждое условие
for k in ("фрукт", "бутерброд", "напиток"):
    bad = [s for s in every if cnt(s, k) == 0]
    print(f"наборов без вида «{k}»: {len(bad)} -> может нарушиться: {'да' if bad else 'нет'}")

# список миров (фруктов, напитков, бутербродов)
worlds = {}
for s in good:
    key = (cnt(s, "фрукт"), cnt(s, "напиток"), cnt(s, "бутерброд"))
    worlds[key] = worlds.get(key, 0) + 1
for key in sorted(worlds):
    print(f"N({key[0]} фр, {key[1]} нап) [бутербродов {key[2]}] = {worlds[key]}")

# C(5, 3) и C(5, 2): тройки бутербродов и пары, оставшиеся на столе; группы пар по первому
triples = list(combinations(SW, 3))
pairs = list(combinations(SW, 2))
print("троек бутербродов C(5, 3):", len(triples), " пар C(5, 2):", len(pairs))
print("группы пар по первому бутерброду:", [sum(1 for p in pairs if p[0] == f) for f in SW])
assert {tuple(x for x in SW if x not in t) for t in triples} == set(pairs)

print("ОТВЕТ N =", len(good))

# ловушки
print("ловушка 1, «ровно один фрукт и ровно один напиток»:", worlds[(1, 1, 3)])
# по одному каждого вида + два из шести оставшихся: число пар (набор, выделенные фрукт, бутерброд, напиток)
over = sum(cnt(s, "фрукт") * cnt(s, "бутерброд") * cnt(s, "напиток") for s in good)
print("ловушка 2, по одному каждого вида и два из шести:", over, "(формула 2 * 5 * 2 * 15 =", 2 * 5 * 2 * 15, ")")
no_fr = sum(1 for s in every if cnt(s, "фрукт") == 0)
no_dr = sum(1 for s in every if cnt(s, "напиток") == 0)
print("ловушка 3, всё минус без фруктов минус без напитков, без возврата:", len(every) - no_fr - no_dr,
      f"({len(every)} - {no_fr} - {no_dr})")
