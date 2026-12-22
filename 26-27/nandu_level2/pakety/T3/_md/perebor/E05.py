# E05: коробка из пяти разных пирожных с витрины: 2 эклера, 3 корзиночки, 5 безе (все десять разные),
# порядок в коробке не важен, в коробке хотя бы одно пирожное каждого вида.
from itertools import combinations, permutations
from collections import Counter

E = ['e1', 'e2']
K = ['k1', 'k2', 'k3']
M = ['m1', 'm2', 'm3', 'm4', 'm5']
ALL = E + K + M
kind = {p: p[0] for p in ALL}

boxes = list(combinations(ALL, 5))
kinds = [set(kind[p] for p in b) for b in boxes]

N = sum(1 for s in kinds if s == {'e', 'k', 'm'})
print('N(наборов) =', N)
print('N(всех наборов) =', len(boxes))
print('N(без эклеров) =', sum(1 for s in kinds if 'e' not in s))
print('N(без корзиночек) =', sum(1 for s in kinds if 'k' not in s))
print('N(без безе) =', sum(1 for s in kinds if 'm' not in s))
print('N(без эклеров и корзиночек) =', sum(1 for s in kinds if not ({'e', 'k'} & s)))
print('таблица пар: без эклеров и безе =', sum(1 for s in kinds if not ({'e', 'm'} & s)),
      '; без корзиночек и безе =', sum(1 for s in kinds if not ({'k', 'm'} & s)))
# сколько раз набор «все пять безе» вычтен в N(без эклеров) + N(без корзиночек) + N(без безе)
only_m = tuple(M)
times = sum(1 for v in 'ekm' if v not in set(kind[p] for p in only_m))
print('набор «все пять безе» вычтен', times, 'раза')

# число порядков, в которых можно взять одни и те же пять пирожных
print('порядков пяти пирожных =', len(list(permutations(range(5)))))

# миры по составу (сколько эклеров, корзиночек, безе) — для сравнения длины пути
worlds = Counter()
for b in boxes:
    c = Counter(kind[p] for p in b)
    if c['e'] and c['k'] and c['m']:
        worlds[(c['e'], c['k'], c['m'])] += 1
print('миры по составу:', dict(sorted(worlds.items())), '; миров', len(worlds))

# ловушки
no_return = len(boxes) - sum(1 for s in kinds if 'e' not in s) - sum(1 for s in kinds if 'k' not in s) \
    - sum(1 for s in kinds if 'm' not in s)
print('ловушка «не вернуть» =', no_return)
# по одному каждого вида, затем два любых из семи оставшихся: считаем все такие построения
build = 0
for e in E:
    for k in K:
        for m in M:
            rest = [p for p in ALL if p not in (e, k, m)]
            build += len(list(combinations(rest, 2)))
print('ловушка «по одному каждого вида, остальные любые» =', build)
no_m_forgot = len(boxes) - sum(1 for s in kinds if 'e' not in s) - sum(1 for s in kinds if 'k' not in s) \
    + sum(1 for s in kinds if not ({'e', 'k'} & s))
print('ловушка «забыть набор без безе» =', no_m_forgot)
