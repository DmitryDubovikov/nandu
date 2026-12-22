"""T2p-O-11: BE с шагом 1/4 см; проверка, что ни одно данное не лишнее."""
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

def tochki(ad, db, be, ec, q=(F(0), F(1))):       # q — направление BC: (0, 1) — прямой угол B
    w = ad + db
    na = lambda s: (w + s * q[0], s * q[1])
    return (0, 0), (w, 0), na(be + ec), (ad, 0), na(be)
nashli = []
for b4 in range(1, 801):
    A, B, C, D, E = tochki(6, 14, F(b4, 4), 11)
    if S(A, B, C) == 3 * S(D, B, E): nashli.append((F(b4, 4), S(A, B, C), S(A, D, E)))
assert nashli == [(10, 210, 30)]
ch = (tochki(ad, db, F(b4, 4), ec, q) for ad, db, ec, b4, q in
      product((6, 7), (12, 14), (11, 22), range(1, 161), ((F(0), F(1)), (F(3, 5), F(4, 5)))))
dan = {'AB ⊥ BC': lambda A, B, C, D, E: C[0] == B[0],
       'AD = 6': lambda A, B, C, D, E: d2(A, D) == 36,
       'DB = 14': lambda A, B, C, D, E: d2(D, B) == 196,
       'EC = 11': lambda A, B, C, D, E: d2(E, C) == 121,
       'S(ABC) = 3 · S(DBE)': lambda A, B, C, D, E: S(A, B, C) == 3 * S(D, B, E)}
assert lishnie(ch, dan, lambda A, B, C, D, E: (S(A, B, C), S(A, D, E))) == {(210, 30)}
print('ok: S(ABC) = 210, S(ADE) = 30, лишних данных нет')
