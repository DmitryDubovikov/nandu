# Перебор «в лоб» к главе 8 учебника Т3 (кусты вдоль дорожки).
# Семь разных саженцев, четыре ямы 1–4, в каждой ровно один, без повторов, порядок важен;
# в яме 1 роза (любая из двух); жасмин посажен.
from itertools import permutations
from math import comb

ROSES = ['красная роза', 'белая роза']
ALL = ROSES + ['сирень', 'жасмин', 'калина', 'барбарис', 'гортензия']
J = 'жасмин'

ok = [p for p in permutations(ALL, 4) if p[0] in ROSES and J in p]
N = len(ok)
print('N(посадок) =', N)
assert N == 120

# 1. N(роз в яме 1), 2. N(ям для жасмина)
r1 = sorted({p[0] for p in ok}, key=ALL.index)
jp = sorted({p.index(J) + 1 for p in ok})
print('розы в яме 1:', r1, '⇒', len(r1))
print('ямы для жасмина:', jp, '⇒', len(jp))
assert len(r1) == 2 and jp == [2, 3, 4]

# варианты по ямам: у ямы 1 меньше, чем у остальных
for i in range(4):
    v = {p[i] for p in ok}
    print(f'яма {i + 1}: годится саженцев {len(v)}')
assert len({p[0] for p in ok}) == 2
assert all(len({p[i] for p in ok}) == 7 for i in (1, 2, 3))

# 3. N(заполнений свободных ям) — одно и то же при любой розе и любой яме жасмина
fill = {}
for p in ok:
    key = (p[0], p.index(J) + 1)
    fill.setdefault(key, set()).add(tuple(x for i, x in enumerate(p) if i != 0 and x != J))
sizes = {k: len(v) for k, v in fill.items()}
print('заполнений свободных ям по (роза, яма жасмина):', sorted(set(sizes.values())))
assert set(sizes.values()) == {20}
for r in ROSES:
    rest = [x for x in ALL if x not in (r, J)]
    print(f'{r} в яме 1 → остаются', rest, len(rest))
    assert len(rest) == 5

# список: красная роза в яме 1, жасмин в яме 2; группы по саженцу в яме 3
print('красная роза в яме 1, жасмин в яме 2: группы по яме 3')
order3 = ['белая роза', 'сирень', 'калина', 'барбарис', 'гортензия']
for x in order3:
    g = [p for p in ok if p[0] == 'красная роза' and p[1] == J and p[2] == x]
    print(' ', x, '→', [p[3] for p in g], len(g))
    assert len(g) == 4 and [p[3] for p in g] == [y for y in order3 if y != x]
assert len([p for p in ok if p[0] == 'красная роза' and p[1] == J]) == 20

# таблица «первым заполнить яму 2»
print('если первым заполнить яму 2:')
for x in ALL:
    g = [p for p in ok if p[1] == x]
    p1 = sorted({p[0] for p in g}, key=ALL.index)
    jr = sorted({p.index(J) + 1 for p in g})
    print(f'  в яме 2: {x}; роз для ямы 1: {len(p1)} {p1}; ямы жасмина: {jr}; посадок: {len(g)}')
    assert len(p1) == (1 if x in ROSES else 2)
    assert jr == ([2] if x == J else [3, 4])

# ловушки
t40 = len([p for p in ok if p[1] == J])
print('ловушка «жасмин в одной определённой яме (2)»:', t40)
assert t40 == 40
t60 = len({(p[0], p.index(J), frozenset(x for i, x in enumerate(p) if i and x != J)) for p in ok})
print('ловушка «свободные ямы без порядка»:', t60)
assert t60 == 2 * 3 * comb(5, 2) == 60
t180 = 0
for r in ROSES:
    for pos in (2, 3, 4):
        for pair in permutations([x for x in ALL if x != r], 2):
            t180 += 1
print('ловушка «в свободные ямы любые два из шести»:', t180)
assert t180 == 180
print('все проверки прошли')
