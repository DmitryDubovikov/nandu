"""Таблица «приём → боевые задачи» учебника Т2″ и её проверка.

python3 26-27/nandu_level2/pakety/T2pp/_md/perebor/pokrytie.py [--stroki]
Проверяет: каждая из 8 задач шапки стоит хотя бы у одного приёма; лишних задач нет; у основного приёма задач не
меньше двух; строка «Боевые задачи (N)» каждой написанной главы совпадает с таблицей; крючок главы совпадает.
"""
import os, re, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T2pp_stranica.md')
src = open(P).read()
head = re.search(r'\*\*Боевые задачи \((\d+)\):\*\* (.+?)</small>', src)
ALL = [re.match(r'(зон|пров|рег|нац) \d{4}(?: I{1,2})?', z.strip()).group(0) for z in head.group(2).split(' · ')]
assert len(ALL) == int(head.group(1)) == len(set(ALL)), len(ALL)

def z(s):
    out = []
    for part in s.split(';'):
        et, *g = part.split()
        for y in g:
            m = re.match(r'(\d\d)(I{0,2})$', y)
            out.append(f'{et} 20{m.group(1)}' + (' ' + m.group(2) if m.group(2) else ''))
    return out

GR = [
 ('Сравнили отрезки на сторонах треугольника, числом дана одна площадь', [
  ('У двух треугольников одна высота ⇒ площади относятся как основания', 'нац 15 17II 23II'),
  ('Числом дана одна площадь ⇒ иди от неё по цепочке', 'нац 15 17II 23II'),
  ('У спрошенного треугольника нет стороны на чертеже ⇒ проведи её', 'рег 13; нац 17II 23II')]),
 ('Сравнили площади двух фигур', [
  ('Площади треугольников с одной высотой сравнили ⇒ основания относятся так же', 'рег 13; нац 15 21II'),
  ('Площади сравнили между собой ⇒ запиши обе через стороны и приравняй', 'рег 15; нац 21II'),
  ('Треугольники стоят между двумя параллельными прямыми ⇒ высота у них одна', 'рег 13; нац 15')]),
 ('Про стороны сказано: «середина», «равны», «во сколько раз», периметр', [
  ('Отрезки сравнили в разах или долях ⇒ измерь их одним кирпичом x', 'пров 19; рег 12 13 15; нац 21II')]),
 ('Спрошена фигура, для которой нет формулы', [
  ('Фигура стоит внутри большой ⇒ вычти из большой лишние куски', 'пров 19; рег 12 13; нац 21II')]),
]
bad = 0
seen, order = set(), {a: i for i, a in enumerate(ALL)}
n = 0
for g, ps in GR:
    if '--stroki' in sys.argv: print('\n##', g)
    for name, s in ps:
        n += 1
        zz = z(s)
        if len(zz) != len(set(zz)): print('⚠ повтор', name); bad = 1
        for a in zz:
            if a not in order: print('⚠ нет в шапке:', a, '—', name); bad = 1
        if len(zz) < 2 and not g.startswith('Редкие'): print('⚠ основной приём с одной задачей:', name); bad = 1
        seen |= set(zz)
        zz.sort(key=lambda a: order[a])
        line = f'<small>**Боевые задачи ({len(zz)}):** ' + ' · '.join(
            re.sub(r'( I{0,2})?$', lambda m: (m.group(1) or '') + (' №5' if a.endswith(' II') else ' №2'), a, count=1) for a in zz) + '</small>'
        if '--stroki' in sys.argv: print(f'{n}. {name}\n   {line}')
        m = re.search(rf'(?m)^## {n}\. (.+?)(?: \(новый\))?$', src)
        if m:
            if m.group(1) != name: print(f'⚠ глава {n}: крючок «{m.group(1)}» ≠ «{name}»'); bad = 1
            if line not in src[m.end():].split('\n## ')[0]: print(f'⚠ глава {n}: строка боевых задач не из таблицы'); bad = 1
miss = [a for a in ALL if a not in seen]
if miss: print('⚠ не покрыты:', miss); bad = 1
print(f'приёмов {n}, задач покрыто {len(seen)} из {len(ALL)}', '⚠' if bad else 'ok')
sys.exit(bad)
