"""T6-50-1: семь домов в ряд, перелёт на 2 или 3 дома; все обходы — перебор всех 7! порядков."""
from itertools import permutations
H = range(1, 8)
A = {h: [k for k in H if abs(h - k) in (2, 3)] for h in H}
print('ходы:', A)
ways = [p for p in permutations(H) if all(b in A[a] for a, b in zip(p, p[1:]))]
one = {min(p, p[::-1], key=lambda q: (q[0] not in (1, 6), q)) for p in ways}      # запись с конца 1 или 6
print('порядков', len(ways), '⇒ обходов', len(one))
TEXT = {(1, 2): (1, 3, 6, 4, 7, 5, 2), (1, 7): (1, 3, 6, 4, 2, 5, 7), (6, 2): (6, 3, 1, 4, 7, 5, 2), (6, 7): (6, 3, 1, 4, 2, 5, 7)}
for ends, q in TEXT.items():
    w = [p for p in one if (p[0], p[-1]) == ends]
    print('на концах', ends, len(w), w); assert w == [q]
assert one == set(TEXT.values())
between = lambda p, x, u, v: any(p[i] == x and {p[i - 1], p[i + 1]} == {u, v} for i in range(1, 6))
for p in ways:                                   # утверждения раздела про концы
    assert (p[0] in (1, 6)) != (p[-1] in (1, 6)) and (p[0] in (2, 7)) != (p[-1] in (2, 7))
    for x, u, v in ((1, 3, 4), (6, 3, 4), (2, 4, 5), (7, 4, 5)):
        assert x in (p[0], p[-1]) or between(p, x, u, v)
for x, y in ((2, 7), (1, 6)):                     # обмен номеров сохраняет схему ходов
    f = lambda h: {x: y, y: x}.get(h, h)
    assert all({f(k) for k in A[h]} == set(A[f(h)]) for h in H)
    assert {tuple(map(f, p)) for p in ways} == set(ways)
    print('обмен', x, y, 'сохраняет ходы и обходы')
print('ловушки: только с дома 1:', sum(p[0] == 1 for p in ways), '| с двух концов отдельно:', len(ways),
      '| 1 и 6 оба между 3 и 4:', sum(between(p, 1, 3, 4) and between(p, 6, 3, 4) for p in ways))
