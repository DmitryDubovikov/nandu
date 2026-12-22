"""Таблица «приём → боевые задачи» учебника Т1′ и её проверка.

python3 26-27/nandu_level2/pakety/T1p/_md/perebor/pokrytie.py [--stroki]
Проверяет: каждая из 20 задач шапки стоит хотя бы у одного приёма; лишних задач нет; у основного приёма задач не
меньше двух, у редкого одна; основных не больше 10; строка «Боевые задачи (N)», крючок и группа каждой написанной
главы совпадают с таблицей.
"""
import os, re, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T1p_stranica.md')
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
 ('Нужны почти в каждой задаче', [
  ('Известны все доли целого, кроме одной ⇒ вычти из 1 все известные доли',
   'инт 20 21 26; зон 13 16 24; пров 14 15 16; рег 13 17; нац 16 19II 24II'),
  ('Известно, какую долю целого составляет число ⇒ умножь число на обратную дробь',
   'инт 20 21; зон 13 16 24; пров 14 16 19; рег 12 13 17 25; нац 19II 24II'),
  ('Доля или скидка ⇒ умножь целое на дробь',
   'инт 21 26; зон 16 24; пров 14 16 19; рег 13 17 18 25; нац 16 19II')]),
 ('Доля взята от части, а не от всего целого', [
  ('Доля взята от части ⇒ иди от известного числа по цепочке целых',
   'рег 12 13; нац 24II'),
  ('Целое разделили двумя способами ⇒ нарисуй таблицу',
   'рег 12; нац 16 24II'),
  ('Число дано для нескольких частей вместе ⇒ вырази каждую долей одного целого',
   'пров 14 16; рег 13')]),
 ('Одну часть сравнили с другой: «вдвое больше», «поровну», «1/4 от числа …»', [
  ('Количества сравнили ⇒ вырази одно через другое',
   'инт 19; зон 13 16 20; пров 16; рег 18 25; нац 16')]),
 ('После изменения дана новая доля: «теперь половина …»', [
  ('Добавили или забрали ⇒ новая доля взята от нового целого',
   'пров 15; рег 18')]),
 ('Редкие приёмы: прочитай один раз', [
  ('К долям прибавлены числа ⇒ эти числа вместе заполняют остаток целого',
   'пров 19'),
  ('Сказано только «больше» или «меньше» ⇒ найди для x границы с двух сторон',
   'нац 19II')]),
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
        if (len(zz) < 2) != redkiy: warn('частота не для этой группы:', name, len(zz))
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
