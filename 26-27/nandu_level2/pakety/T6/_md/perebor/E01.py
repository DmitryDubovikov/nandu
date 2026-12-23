"""Глава 1: четыре кружка по кругу 1–2–3–4–1, пять цветов. Полный перебор всех 5⁴ раскрасок."""
from itertools import product
E = [(1, 2), (2, 3), (3, 4), (4, 1)]
vse = [dict(zip((1, 2, 3, 4), c)) for c in product('КСЗЖФ', repeat=4)]
def ok(c, edges): return all(c[u] != c[v] for u, v in edges)
g = [c for c in vse if ok(c, E)]
print('всех раскрасок', len(vse), '· годных', len(g))
itog = {}
for name, f in (('1 и 3 одного цвета', lambda c: c[1] == c[3]), ('1 и 3 разного цвета', lambda c: c[1] != c[3])):
    w = [c for c in g if f(c)]
    nech = {(c[1], c[3]) for c in w}
    chet = {n: {(c[2], c[4]) for c in w if (c[1], c[3]) == n} for n in nech}
    itog[name] = (len(w), len(nech), {len(s) for s in chet.values()})
    print(f'N({name}) = {len(w)}: раскрасок 1, 3 — {len(nech)}; раскрасок 2, 4 при каждой — {itog[name][2]}')
    for n in (('К', 'К'), ('К', 'С')):
        if n in chet: print('  1, 3 =', n, '⇒ (2, 4):', sorted(chet[n], key=lambda p: ['КСЗЖФ'.index(x) for x in p]))
assert len(vse) == 625 and len(g) == 260 and itog == {'1 и 3 одного цвета': (80, 5, {16}), '1 и 3 разного цвета': (180, 20, {9})}
# ловушки
l1 = sum(ok(c, E[:3]) for c in vse)                                     # забыт отрезок 4–1
l2 = itog['1 и 3 разного цвета'][0]                                      # забыт мир «одного цвета»
l3 = sum(ok(c, [(1, 2), (4, 1)]) for c in vse)                           # кружкам 2 и 4 запрещён только цвет кружка 1
print('ловушки:', l1, l2, l3)
assert (l1, l2, l3) == (320, 180, 400) and l1 == 5 * 4 * 4 * 4 and l3 == 80 + 20 * 4 * 4
