"""Глава 5: дом из 8 этажей, лифт на 4 или на 5 этажей вверх и вниз. Перебор всех 8! порядков этажей."""
from itertools import permutations

FL = range(1, 9)
move = {a: [b for b in FL if abs(a - b) in (4, 5)] for a in FL}
for a in FL:
    print('с этажа', a, '→', move[a])


def tours(m):
    return [p for p in permutations(FL) if all(b in m[a] for a, b in zip(p, p[1:]))]


T = tours(move)
print('маршрутов', len(T), T)
once = [p for p in T if p[0] < p[-1]]
print('обходов без учёта направления', len(once), once)
print('начальные этажи маршрутов', sorted({p[0] for p in T}))


def stuck(path):
    nxt = [b for b in move[path[-1]] if b not in path]
    return [path] if not nxt else [q for b in nxt for q in stuck(path + [b])]


for a in FL:
    for q in stuck([a]):
        print('старт', a, 'путь до тупика', q, 'не пройдены', [x for x in FL if x not in q])
up = {a: [b for b in FL if b - a in (4, 5)] for a in FL}
print('ловушка «только вверх»: ходы', up, 'обходов', len(tours(up)))
