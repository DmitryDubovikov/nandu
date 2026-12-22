"""T2p-O-9: AC на оси x; единственность по высоте BK и проверка, что ни одно данное не лишнее."""
from fractions import Fraction as F
from itertools import product
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def d2(p, q): return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
def lishnie(chertezhi, dannye, otvet):
    """Все данные вместе дают один ответ; без любого одного данного ответов больше одного."""
    ch = list(chertezhi)
    otv = lambda ds: {otvet(*c) for c in ch if all(d(*c) for d in ds)}
    for name in dannye:
        n = len(otv([d for m, d in dannye.items() if m != name]))
        print(f"  без «{name}»: ответов {n}"); assert n > 1, name
    return otv(dannye.values())

nashli = []
for h4 in range(4 * 11 + 1, 401):                 # AB = BC и K — середина ⇒ B над K
    h = F(h4, 4)
    A, B, C, K, D, E = (0, 0), (12, h), (24, 0), (12, 0), (12, h - 11), (32, 0)
    assert d2(A, B) == d2(B, C)
    if S(A, C, D) == 60: nashli.append((S(A, B, C), S(B, D, E)))
assert nashli == [(192, 110)]
def ch():                                         # B может быть и не над K: BK = 5m, сдвиг 3m, высота 4m
    for w, ce, bd in product((20, 24), (8, 9), (11, 13)):
        for k in {F(w, 2), F(w, 2) - F(207, 20)}:
            for p, h, bk in [(k, F(q), F(q)) for q in (16, 17, 18)] + [(k + F(207, 20), F(69, 5), F(69, 4))]:
                if not 0 < k < w: continue
                B, K = (p, h), (k, F(0)); assert d2(B, K) == bk ** 2
                t = bd / bk; D = (p + (k - p) * t, h * (1 - t))
                yield (0, 0), B, (w, 0), D, (w + ce, 0), K
dan = {'AB = BC': lambda A, B, C, D, E, K: d2(A, B) == d2(B, C),
       'AC = 24': lambda A, B, C, D, E, K: d2(A, C) == 24 ** 2,
       'K — середина AC': lambda A, B, C, D, E, K: d2(A, K) == d2(K, C),
       'BD = 11': lambda A, B, C, D, E, K: d2(B, D) == 121,
       'CE = 8': lambda A, B, C, D, E, K: d2(C, E) == 64,
       'S(ACD) = 60': lambda A, B, C, D, E, K: S(A, C, D) == 60}
assert lishnie(ch(), dan, lambda A, B, C, D, E, K: (S(A, B, C), S(B, D, E))) == {(192, 110)}
print('ok: S(ABC) = 192, S(BDE) = 110, лишних данных нет')
