# T3-70-1: выставка. В запаснике 11 разных картин, все написаны в разные годы:
# 2 картины Альбы, 2 картины Бруно, 7 картин Веги. На стену вешают 7 картин в ряд по годам написания
# (самая ранняя слева). На стене должны быть картины всех трёх художников.
# Сколькими разными способами может выглядеть стена?
# Перебор «в лоб»: все упорядоченные ряды из 7 разных картин, отбор по условиям.
from itertools import permutations, combinations
from collections import Counter

A = ['А1', 'А2']
B = ['Б1', 'Б2']
V = ['В1', 'В2', 'В3', 'В4', 'В5', 'В6', 'В7']
ALL = A + B + V
year = {p: i for i, p in enumerate(ALL)}      # годы написания: все разные (любой фиксированный порядок)
who = {p: p[0] for p in ALL}

walls = set()
for row in permutations(ALL, 7):
    if any(year[row[i]] > year[row[i + 1]] for i in range(6)):
        continue                               # висят не по годам
    if set(who[p] for p in row) != {'А', 'Б', 'В'}:
        continue                               # нет какого-то художника
    walls.add(row)
print('N(стен) =', len(walls))

sets = list(combinations(ALL, 7))
ks = [set(who[p] for p in s) for s in sets]
N = sum(1 for k in ks if k == {'А', 'Б', 'В'})
print('N(наборов) =', N)
print('N(всех наборов) =', len(sets))
print('N(без картин Альбы) =', sum(1 for k in ks if 'А' not in k))
print('N(без картин Бруно) =', sum(1 for k in ks if 'Б' not in k))
print('N(без картин Веги) =', sum(1 for k in ks if 'В' not in k))
print('N(без картин Альбы и Бруно) =', sum(1 for k in ks if not ({'А', 'Б'} & k)))
print('наименьшее число картин Веги в наборе =', min(Counter(who[p] for p in s)['В'] for s in sets))

# порядков четырёх картин
print('N(порядков четырёх картин) =', len(list(permutations(range(4)))))

# лесенка пар картин, оставшихся в запаснике, в мире «без картин Альбы»: длины групп
nine = B + V
groups = Counter(p for p, q in combinations(nine, 2))
print('лесенка (первая картина пары: строк) =', [(p, groups[p]) for p in nine if groups[p]])
print('пар из девяти =', len(list(combinations(nine, 2))))

# миры по составу (картин Альбы, Бруно, Веги)
worlds = Counter()
for s in sets:
    c = Counter(who[p] for p in s)
    if c['А'] and c['Б'] and c['В']:
        worlds[(c['А'], c['Б'], c['В'])] += 1
print('миры по составу:', dict(sorted(worlds.items())), '; миров', len(worlds))

# ловушки
no_return = len(sets) - sum(1 for k in ks if 'А' not in k) - sum(1 for k in ks if 'Б' not in k)
print('ловушка «не вернуть» =', no_return)
build = 0
for a in A:
    for b in B:
        rest = [p for p in ALL if p not in (a, b)]
        build += len(list(combinations(rest, 5)))
print('ловушка «одна Альбы, одна Бруно, остальные пять любые» =', build)
orders = sum(1 for s in sets if set(who[p] for p in s) == {'А', 'Б', 'В'}
             for _ in permutations(s))
print('ловушка «порядок на стене любой» =', orders)
