"""Таблица «приём → боевые задачи» учебника Т1⁗ и её проверка.

python3 26-27/nandu_level2/pakety/T1pppp/_md/perebor/pokrytie.py [--stroki]
Проверяет: каждая из 3 задач шапки стоит хотя бы у одного приёма; лишних задач нет; основных приёмов не больше 10 (у типа три боевые
задачи: приём из одной задачи основной, если без него она не решается); строка «Боевые задачи (N)», крючок и группа каждой написанной
главы совпадают с таблицей.
"""
import os, re, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T1pppp_stranica.md')
src = open(P).read()
head = re.search(r'\*\*Боевые задачи \((\d+)\):\*\* (.+?)</small>', src)
ALL = [re.match(r'(инт|зон|пров|рег|нац) \d{4}(?: metro)?(?: I{1,2})? №\d', z.strip()).group(0) for z in head.group(2).split(' · ')]
assert len(ALL) == int(head.group(1)) == len(set(ALL)), len(ALL)
KEY = {}
for a in ALL:
    m = re.match(r'(\S+) 20(\d\d)(?: metro)?(?: (I{1,2}))? №', a)
    KEY[f'{m.group(1)} {m.group(2)}{m.group(3) or ""}'] = a

def z(s):
    return [f'{part.split()[0]} {y}' for part in s.split(';') for y in part.split()[1:]]

GR = [
 ('Нужны в каждой задаче', [
  ('Один человек может иметь сразу два признака ⇒ раздели всех на четыре группы',
   'рег 12 13 20'),
  ('Сказано про всех, у кого есть признак, без слова «только» ⇒ это две группы вместе: «только этот» и «оба»',
   'рег 12 13 20')]),
 ('Спрошено «только один из двух» или «ни одного»', [
  ('Спрошено «только один из двух» или «ни одного» ⇒ вычти из всех людей остальные группы',
   'рег 12 13')]),
 ('Вместо чисел даны доли или сравнения: «четверть из них», «вдвое больше»', [
  ('Число — это доля не всего целого, а его части ⇒ найди сначала эту часть, потом всё целое',
   'рег 12 13'),
  ('Число дано для нескольких частей вместе ⇒ найди долю каждой части от всего целого и сложи доли',
   'рег 13'),
  ('Сказано «вдвое больше» или «на 5 больше» ⇒ запиши одно количество через другое',
   'рег 20')]),
]
bad, n, osn = 0, 0, 0
seen, order = set(), {a: i for i, a in enumerate(ALL)}
def warn(*a):
    global bad
    bad = 1; print('⚠', *a)
for g, ps in GR:
    if '--stroki' in sys.argv: print('\n## Группа:', g)
    for name, s in ps:
        n += 1
        ks = z(s)
        for k in ks:
            if k not in KEY: warn('нет в шапке:', k, '—', name)
        zz = [KEY[k] for k in ks if k in KEY]
        if len(zz) != len(set(zz)): warn('повтор', name)
        redkiy = g.startswith('Редкие'); osn += not redkiy
        seen |= set(zz)
        zz.sort(key=lambda a: order[a])
        line = f'<small>**Боевые задачи ({len(zz)}):** ' + ' · '.join(zz) + '</small>'
        if '--stroki' in sys.argv: print(f'{n}. {name}\n   {line}')
        m = re.search(rf'(?m)^## {n}\. (.+?)(?: \(новый\))?$', src)
        if m:
            if m.group(1) != name: warn(f'глава {n}: крючок «{m.group(1)}» ≠ «{name}»')
            if line not in src[m.end():].split('\n## ')[0]: warn(f'глава {n}: строка боевых задач не из таблицы')
            grs = re.findall(r'(?m)^## Группа: (.+)$', src[:m.start()])
            if not grs or grs[-1] != g: warn(f'глава {n}: группа «{grs[-1:]}» ≠ «{g}»')
        elif '--stroki' not in sys.argv: warn(f'главы {n} нет')
miss = [a for a in ALL if a not in seen]
if miss: warn('не покрыты:', miss)
if osn > 10: warn('основных приёмов', osn)
print(f'приёмов {n} (основных {osn}), задач покрыто {len(seen)} из {len(ALL)}', '⚠' if bad else 'ok')
sys.exit(bad)
