"""Глава 10. Пример 1: BDRZ ⊃ EHNU ⊃ FJPT, закрашено 300. Пример 2: квадраты с общим центром, рамка шириной 3, площадь 168."""
from fractions import Fraction as F
def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(p):            # все контуры идут вдоль осей
    d = [(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(p, p[1:] + p[:1])]
    assert all(0 in t for t in d)
    return sum(map(sum, d))
def pr(x, y, w, h):
    return [(x, y), (x, y + h), (x + w, y + h), (x + w, y)]
def vnutri(a, b):    # прямоугольник a строго внутри b
    return min(p[0] for p in b) < min(p[0] for p in a) and max(p[0] for p in a) < max(p[0] for p in b) and \
           min(p[1] for p in b) < min(p[1] for p in a) and max(p[1] for p in a) < max(p[1] for p in b)
g = [F(i, 4) for i in range(1, 241)]          # длины до 60 см с шагом 1/4

# ---------- пример 1: координаты рисунка в кирпичах, кирпич 5 см
x = F(5)
k = lambda t: x * F(t)
B, E, J = pr(0, 0, 5 * x, 4 * x), pr(k('0.8'), k('0.45'), 3 * x, 3 * x), pr(k('2.25'), k('1.85'), x, x)
assert vnutri(E, B) and vnutri(J, E)
def polosy(v, n):    # рамка = 4 прямоугольника: два во всю ширину и два между ними — независимый счёт без вычитания
    (x0, y0), (x1, y1), (a0, b0), (a1, b1) = v[0], v[2], n[0], n[2]
    return (x1 - x0) * (b0 - y0) + (x1 - x0) * (y1 - b1) + (a0 - x0) * (b1 - b0) + (x1 - a1) * (b1 - b0)
assert polosy(B, E) == S(B) - S(E) == 11 * x * x and polosy(E, J) == S(E) - S(J) == 8 * x * x
assert polosy(B, E) + S(J) == 300 and polosy(E, J) == 200 and P(E) == 60
def e1(fj, eh, dr, bd):                       # закрашено; ответы а), б)
    return bd * dr - eh * eh + fj * fj, (eh * eh - fj * fj, 4 * eh)
assert [t for t in g if e1(t, 3 * t, 4 * t, 5 * t)[0] == 300] == [5]
bez = [{e1(t, 3 * t, 4 * t, 5 * t)[1] for t in g}]                                             # без площади
G = g[:120]
bez.append({e1(t, q, 4 * t, 5 * t)[1] for t in G for q in G if t < q < 4 * t and e1(t, q, 4 * t, 5 * t)[0] == 300})
bez.append({e1(t, 3 * t, q, 5 * t)[1] for t in G for q in G if q > 3 * t and e1(t, 3 * t, q, 5 * t)[0] == 300})
bez.append({e1(t, 3 * t, 4 * t, q)[1] for t in G for q in G if q > 3 * t and e1(t, 3 * t, 4 * t, q)[0] == 300})
assert all(len({o[i] for o in m}) > 1 for m in bez for i in (0, 1)), [len(m) for m in bez]

# ---------- пример 2
def e2(x, w):
    a = x + 2 * w
    G_, L, S_, W = (0, a), (a, a), (a, 0), (0, 0)
    K, M, Q, V = (w, a - w), (a - w, a - w), (a - w, w), (w, w)
    tr = [[G_, L, M, K], [L, S_, Q, M], [S_, W, V, Q], [W, G_, K, V]]
    return [G_, L, S_, W], [K, M, Q, V], tr
vn, nu, tr = e2(F(11), F(3))
assert {S(t) for t in tr} == {42} and sum(map(S, tr)) + S(nu) == S(vn) and vnutri(nu, vn)
c = F(17, 2)                                  # поворот на четверть оборота вокруг центра переводит трапецию в соседнюю
pov = lambda p: (c + (p[1] - c), c - (p[0] - c))
assert all({pov(p) for p in tr[i]} == set(tr[(i + 1) % 4]) for i in range(4))
assert S([(3, 14), (3, 17), (14, 17), (14, 14)]) + 2 * S([(0, 17), (3, 17), (3, 14)]) == S(tr[0]) == 3 * 11 + 9
tochki = dict(zip('GLSWKMQV', vn + nu))
assert S([tochki[b] for b in 'GLMK']) == F(168, 4) == 42          # ответ в)
assert sum(map(S, tr)) == 168 and S(nu) == 121 and P(vn) == 68
vse = [(x, w, (x + 2 * w) ** 2 - x * x, (x * x, 4 * (x + 2 * w))) for x in g for w in g]
assert [(x, w) for x, w, s, o in vse if w == 3 and s == 168] == [(11, 3)]
for m in ({o for _, w, s, o in vse if w == 3}, {o for _, w, s, o in vse if s == 168}):
    assert len({o[0] for o in m}) > 1 and len({o[1] for o in m}) > 1
print('ok: пример 1 — x = 5, ответы 200 и 60; пример 2 — x = 11, ответы 121, 68 и 42; решения единственны, лишних данных нет')
