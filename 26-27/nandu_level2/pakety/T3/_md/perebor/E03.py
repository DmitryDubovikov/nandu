#!/usr/bin/env python3
"""Перебор к главе 3 учебника Т3: треугольные значки, пять цветов в углах, поворот — тот же значок,
переворачивать нельзя. Перебор «в лоб»: все 125 записей по часовой стрелке, склейка записей, переходящих
друг в друга поворотом; проверяются ответ, миры, списки главы и числа ловушек."""
from itertools import product, combinations

COL = 'КСЖЗБ'                      # красный, синий, жёлтый, зелёный, белый — в этом порядке


def rotations(r):
    return {r[i:] + r[:i] for i in range(3)}


def mirror(r):
    return (r[0], r[2], r[1])


records = list(product(COL, repeat=3))
badges = {min(rotations(r)) for r in records}           # значок = класс записей по повороту
print('записей всего:', len(records))
print('значков (ответ):', len(badges))
assert len(badges) == 45

# миры по числу одинаковых цветов
def world(b):
    return {1: 'три одинаковых', 2: 'два одинаковых', 3: 'три разных'}[len(set(b))]

w = {}
for b in badges:
    w[world(b)] = w.get(world(b), 0) + 1
print('миры:', w)
assert w == {'три одинаковых': 5, 'два одинаковых': 20, 'три разных': 20}

# список рамки: разных записей у значка
for r in [tuple('ККК'), tuple('ККС'), tuple('КСЖ'), tuple('КЖС')]:
    rot = [r[i:] + r[:i] for i in range(3)]
    print('повороты', ''.join(r), '→', [''.join(x) for x in rot], 'разных:', len(set(rot)))
assert len(rotations(tuple('ККК'))) == 1 and len(rotations(tuple('ККС'))) == 3
assert rotations(tuple('КСЖ')) == {tuple('КСЖ'), tuple('СЖК'), tuple('ЖКС')}
assert rotations(tuple('КЖС')) == {tuple('КЖС'), tuple('ЖСК'), tuple('СКЖ')}
assert not rotations(tuple('КСЖ')) & rotations(tuple('КЖС'))      # (К, С, Ж) и (К, Ж, С) — разные значки

# мир «два одинаковых»: все записи из К, К, С — один значок; группы списка 5 × 4
kks = [r for r in records if sorted(r) == sorted('ККС')]
assert len(kks) == 3 and len({min(rotations(r)) for r in kks}) == 1
groups2 = {}
for b in badges:
    if len(set(b)) == 2:
        rep = [x for x in COL if b.count(x) == 2][0]
        groups2.setdefault(rep, set()).add([x for x in b if x != rep][0])
print('два одинаковых, группы по повторяющемуся:', {k: len(v) for k, v in groups2.items()})
assert len(groups2) == 5 and all(len(v) == 4 for v in groups2.values())

# мир «три разных»: из К, С, Ж шесть записей, два значка; наборов C(5, 3) = 6 + 3 + 1
ksz = [r for r in records if set(r) == set('КСЖ')]
assert len(ksz) == 6 and len({min(rotations(r)) for r in ksz}) == 2
sets3 = list(combinations(COL, 3))
by_first = {c: [''.join(s) for s in sets3 if s[0] == c] for c in COL}
print('наборы из трёх разных по первому цвету:', {c: len(v) for c, v in by_first.items()})
print('  группа К:', by_first['К'], ' группа С:', by_first['С'], ' группа Ж:', by_first['Ж'])
assert [len(by_first[c]) for c in COL] == [6, 3, 1, 0, 0] and len(sets3) == 10
for s in sets3:
    recs = [r for r in records if set(r) == set(s)]
    assert len({min(rotations(r)) for r in recs}) == 2

# ловушки
trap_rot = len(records)                                                   # повёрнутые — разные
trap_flip = len({min(rotations(r) | rotations(mirror(r))) for r in records})   # можно переворачивать
trap_kks = w['три одинаковых'] + sum(1 for r in records if len(set(r)) == 2) + w['три разных']
print('ловушки: повёрнутые разные', trap_rot, '| переворачивать можно', trap_flip,
      '| (К, К, С), (К, С, К), (С, К, К) разные', trap_kks)
assert (trap_rot, trap_flip, trap_kks) == (125, 35, 85)
print('OK')
