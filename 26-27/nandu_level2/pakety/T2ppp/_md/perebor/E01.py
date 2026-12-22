"""Глава 1: точки в координатах, детали без дыр и наложений, данные, ответы, единственность, нет лишних данных.
Стороны детали w (вдоль основания стоячей) и l перебираются по сетке 1/4 см."""
from fractions import Fraction as F
S = lambda *p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
per = lambda r: 2 * (r[2] - r[0] + r[3] - r[1])
pl = lambda r: (r[2] - r[0]) * (r[3] - r[1])


def pokryto(b, det):
    """Детали лежат внутри прямоугольника b, не накладываются, сумма площадей равна площади b."""
    for i, r in enumerate(det):
        if not (b[0] <= r[0] < r[2] <= b[2] and b[1] <= r[1] < r[3] <= b[3]): return False
        for q in det[i + 1:]:
            if min(r[2], q[2]) > max(r[0], q[0]) and min(r[3], q[3]) > max(r[1], q[1]): return False
    return sum(map(pl, det)) == pl(b)


def ravny(det):
    return len({tuple(sorted((r[2] - r[0], r[3] - r[1]))) for r in det}) == 1


def p1(w1, h1, w2, h2):
    """Снизу 4 детали w1 × h1, сверху 3 детали w2 × h2; None — рядов одной ширины не вышло."""
    if 4 * w1 != 3 * w2: return None
    W, H = 4 * w1, h1 + h2
    det = [(i * w1, 0, (i + 1) * w1, h1) for i in range(4)] + [(i * w2, h1, (i + 1) * w2, H) for i in range(3)]
    assert pokryto((0, 0, W, H), det)
    E, J, T, M = (0, h1), (W, h1), (W, H), (w2, H)
    return det, 2 * (W + H), per(det[0]), S(E, J, T, M)


def p2(w1, h1, w2, h2, h):
    """Снизу 3 детали w1 × h1, сверху 5 деталей w2 × h2, между рядами DGHL высотой h."""
    if 3 * w1 != 5 * w2: return None
    W, H = 3 * w1, h1 + h + h2
    seryy = (0, h1, W, h1 + h)
    det = [(i * w1, 0, (i + 1) * w1, h1) for i in range(3)] + [(i * w2, h1 + h, (i + 1) * w2, H) for i in range(5)]
    assert pokryto((0, 0, W, H), det + [seryy])
    return det, W == H, per(seryy), pl(det[0]), 2 * (W + H)


N = [F(i, 4) for i in range(1, 400)]
# единственность: равные детали, снизу стоят (w × l), сверху лежат (l × w); обе стороны свободны
r1 = [(w, l) + p1(w, l, l, w)[1:] for w in N for l in N if p1(w, l, l, w) and p1(w, l, l, w)[1] == 190]
assert r1 == [(15, 20, 190, 70, 750)], r1
assert ravny(p1(15, 20, 20, 15)[0])
r2 = []
for w in N:
    for l in N:
        if 3 * l != 5 * w: continue
        for h in N:
            t = p2(l, w, w, l, h)
            if t[1] and t[2] == 88: r2.append((w, l, h) + t[2:])
assert r2 == [(6, 10, 14, 88, 60, 120)], r2
assert ravny(p2(10, 6, 6, 10, 14)[0])
print('ok: пример 1 — P(детали) = 70, S(EJTM) = 750; пример 2 — S(детали) = 60, P(BFQV) = 120; решения единственны')

otv = lambda t: t[-2:]
# пример 1 без периметра; без равенства деталей двух рядов
assert otv(p1(3, 4, 4, 3)) != (70, 750)
t = p1(15, 25, 20, 10)
assert t[1] == 190 and not ravny(t[0]) and otv(t) != (70, 750)
# пример 2 без периметра; без слова «квадрат»; без равенства деталей
t = p2(5, 3, 3, 5, 7)
assert t[1] and otv(t) != (60, 120)
t = p2(5, 3, 3, 5, 29)
assert ravny(t[0]) and t[2] == 88 and not t[1] and otv(t) != (60, 120)
t = p2(10, 8, 6, 8, 14)
assert t[1] and t[2] == 88 and not ravny(t[0]) and otv(t) != (60, 120)
print('ok: без любого одного данного ответы не единственны')
