"""Глава 5: фигура HLTGFR из девяти равных квадратов (5 + 4), периметр 56; площади HKT и HET. Точки в координатах."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(*p):          # все стороны контура идут вдоль осей
    d = [(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(p, p[1:] + p[:1])]
    assert all(0 in t for t in d)
    return sum(map(sum, d))
def tochki(w, h):   # деталь w × h; у квадрата w = h
    k = dict(H=(0, 0), L=(0, 2), T=(5, 2), G=(5, 1), F=(4, 1), R=(4, 0), E=(0, 1), K=(2, 0))
    return {n: (F(w) * a, F(h) * b) for n, (a, b) in k.items()}
def otvety(q):
    return S(q['H'], q['K'], q['T']), S(q['H'], q['E'], q['T'])
def kontur(q):
    return tuple(q[n] for n in 'HLTGFR')
# 1. детали равны и покрывают фигуру: клетки разные, все внутри контура, сумма площадей = площадь фигуры
q = tochki(4, 4)
det = [(i, 0) for i in range(4)] + [(i, 1) for i in range(5)]
assert len(set(det)) == 9 and all(i < (4 if j == 0 else 5) for i, j in det)
assert sum(S((4*i, 4*j), (4*i+4, 4*j), (4*i+4, 4*j+4), (4*i, 4*j+4)) for i, j in det) == S(*kontur(q)) == 144
# 2. данное и ответы; прямых углов в треугольниках нет
assert P(*kontur(q)) == 56 and otvety(q) == (32, 40)
for t in ('HKT', 'HET'):
    for v in range(3):
        o, a, b = q[t[v]], q[t[v - 1]], q[t[v - 2]]
        assert (a[0] - o[0]) * (b[0] - o[0]) + (a[1] - o[1]) * (b[1] - o[1]) != 0
# стороны HT, KT, ET лежат внутри фигуры: над вырезом (4x … 5x) они не ниже GF
for n in 'HKE':
    (x0, y0), (x1, y1) = q[n], q['T']
    assert y0 + (y1 - y0) * (16 - x0) / (x1 - x0) >= 4
# 3. единственность: стороны детали w, h по сетке 1/4 см до 30 см
g = [F(i, 4) for i in range(1, 121)]
vse = [(w, h, tochki(w, h)) for w in g for h in g]
n = [(w, h) + otvety(t) for w, h, t in vse if w == h and P(*kontur(t)) == 56]
assert n == [(4, 4, 32, 40)], n
# 4. лишних данных нет: без «квадраты» и без периметра оба ответа не единственны
bez_kv = {otvety(t) for w, h, t in vse if P(*kontur(t)) == 56}
bez_p = {otvety(t) for w, h, t in vse if w == h}
for m in (bez_kv, bez_p):
    assert len({a for a, _ in m}) > 1 and len({b for _, b in m}) > 1
print('ok: x = 4, S(HKT) = 32, S(HET) = 40; решение единственно, лишних данных нет')
