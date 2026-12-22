"""T2p-O-10: AC с шагом 1/4 см, место E на AC любое; проверка, что ни одно данное не лишнее."""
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

def tochki(w, e, be, df, cf, sb=0, sd=0):          # sb, sd — сдвиг вершин B и D вбок: 0 — перпендикуляр
    hb, hd = (be * F(4, 5), df * F(4, 5)) if sb and sd else (be * F(4, 5) if sb else be, df * F(4, 5) if sd else df)
    return (0, 0), (e + sb * be * F(3, 5), hb), (w, 0), (w - cf - sd * df * F(3, 5), -hd), (e, 0), (w - cf, 0)
otvet = lambda A, B, C, D, E, f: (S(A, B, C), S(A, B, f, D))
nashli, mest = set(), 0
for w4 in range(4 * 8 + 1, 401):
    w = F(w4, 4)
    for e in range(1, int(w - 8) + 1):
        t = tochki(w, e, 18, 12, 8)
        if S(*t[:4]) == 600: mest += 1; nashli.add((w, *otvet(*t)))
print('мест E:', mest)
assert nashli == {(40, 360, 480)}
ch = (tochki(F(w), 10, be, df, cf, sb, sd) for w, be, df, cf, sb, sd in
      product([F(x, 4) for x in range(120, 241)] + [F(1200) / (F(72, 5) + 12), F(1200) / (18 + F(48, 5))], (18, 20), (12, 22), (8, 10), (0, 1), (0, 1)))
dan = {'BE ⊥ AC': lambda A, B, C, D, E, f: B[0] == E[0],
       'BE = 18': lambda A, B, C, D, E, f: d2(B, E) == 324,
       'DF ⊥ AC': lambda A, B, C, D, E, f: D[0] == f[0],
       'DF = 12': lambda A, B, C, D, E, f: d2(D, f) == 144,
       'CF = 8': lambda A, B, C, D, E, f: d2(C, f) == 64,
       'S(ABCD) = 600': lambda A, B, C, D, E, f: S(A, B, C, D) == 600}
assert lishnie(ch, dan, otvet) == {(360, 480)}
print('ok: S(ABC) = 360, S(ABFD) = 480 при любом месте E, лишних данных нет')
