# Перебор «в лоб» к главе 8 учебника Т3 (код сундука).
# Знаки: буквы Л, М, Р и цифры 1, 2, 3; код из 4 разных знаков, порядок важен;
# код начинается с буквы; в коде есть цифра 3.
from itertools import permutations, product
from math import comb

LET = ['Л', 'М', 'Р']
DIG = ['1', '2', '3']
ALL = LET + DIG

codes = [c for c in permutations(ALL, 4) if c[0] in LET and '3' in c]
N = len(codes)
print('N(кодов) =', N)
assert N == 108

# 1. N(букв на месте 1), N(мест для 3)
first = sorted({c[0] for c in codes})
pos3 = sorted({c.index('3') + 1 for c in codes})
print('буквы на месте 1:', first, '⇒', len(first))
print('места для 3:', pos3, '⇒', len(pos3))
assert len(first) == 3 and pos3 == [2, 3, 4]

# 2. N(заполнений свободных мест) — одно и то же при любой букве и любом месте 3
fill = {}
for c in codes:
    key = (c[0], c.index('3') + 1)
    fill.setdefault(key, set()).add(tuple(x for i, x in enumerate(c) if i != 0 and x != '3'))
sizes = {k: len(v) for k, v in fill.items()}
print('заполнений свободных мест по (буква, место 3):', sorted(set(sizes.values())))
assert set(sizes.values()) == {12}
# остающиеся знаки при разных буквах
for l in ['Л', 'Р']:
    rest = sorted(set(ALL) - {l, '3'}, key=ALL.index)
    print(f'{l} на месте 1 → остаются', rest)

# список первой группы: Л на месте 1, 3 на месте 2; места 3 и 4
print('Л на 1, 3 на 2: группы по знаку на месте 3')
for x in ['М', 'Р', '1', '2']:
    g = [c for c in codes if c[0] == 'Л' and c[1] == '3' and c[2] == x]
    print(' ', x, '→', [c[3] for c in g], len(g))
    assert len(g) == 3

# таблица «начать со свободного места 2»
print('если первым заполнить место 2:')
for x in ALL:
    g = [c for c in codes if c[1] == x]
    p1 = sorted({c[0] for c in g}, key=ALL.index)
    print(f'  на месте 2: {x}; букв для места 1: {len(p1)} {p1}; 3 уже стоит: {x == "3"}; кодов: {len(g)}')

# ловушки
t36 = len([c for c in codes if c[1] == '3'])
print('ловушка «3 на одном определённом месте (2)»:', t36)
assert t36 == 36
t54 = 3 * 3 * comb(4, 2)
# в лоб: (буква, место 3, неупорядоченная пара знаков на свободных местах)
t54b = len({(c[0], c.index('3'), frozenset(x for i, x in enumerate(c) if i and x != '3')) for c in codes})
print('ловушка «свободные места без порядка»:', t54b)
assert t54b == t54 == 54
# забыть, что 3 уже стоит: на свободные места — любые два разных из пяти знаков, кроме буквы на месте 1
t180 = 0
for l in LET:
    for p in [1, 2, 3]:
        for pair in permutations([x for x in ALL if x != l], 2):
            t180 += 1
print('ловушка «на свободные места любые из пяти знаков»:', t180)
assert t180 == 180
print('все проверки прошли')
