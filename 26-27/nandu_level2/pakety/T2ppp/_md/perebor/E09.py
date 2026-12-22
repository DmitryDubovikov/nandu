"""Глава 9, два примера: детали без дыр и наложений, данные и ответы по координатам, единственность, нет лишних данных. Сетка 1/2 см."""
from fractions import Fraction as F


def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def P(p):      # контур со сторонами вдоль осей
    return sum(abs(p[i][0] - p[(i + 1) % len(p)][0]) + abs(p[i][1] - p[(i + 1) % len(p)][1]) for i in range(len(p)))


def ukladka(det, celoe):
    """Детали (x0, y0, ширина, высота) не накладываются, лежат внутри celoe и дают в сумме его площадь."""
    X0, Y0, W, H = celoe
    for i, (a, b, w, h) in enumerate(det):
        assert X0 <= a and Y0 <= b and a + w <= X0 + W and b + h <= Y0 + H
        for c, d, u, v in det[:i]:
            assert a + w <= c or c + u <= a or b + h <= d or d + v <= b
    assert sum(w * h for _, _, w, h in det) == W * H


# === Пример 1. Лежачая деталь a × b, стоячая d × e, EQ = v, UE = u
def t1(a, d, H, u, v):
    return dict(J=(0, 0), S=(a + 3 * d, 0), W=(a + 3 * d, H), U=(0, H), E=(u, H), Q=(u, H + v), H=(0, H + v))


k = lambda t, s: [t[b] for b in s]
t = t1(*map(F, (12, 4, 12, 12, 16)))
det = [(0, 4 * i, 12, 4) for i in range(3)] + [(12 + 4 * i, 0, 4, 12) for i in range(3)]
ukladka(det, (0, 0, 24, 12))
assert {tuple(sorted(d[2:])) for d in det} == {(4, 12)} and t['S'] == (24, 0) and t['W'] == (24, 12)
assert S(k(t, 'UEQH')) == F(2, 3) * S(k(t, 'JSWU')) and P(k(t, 'JSWEQH')) == 104
assert (P(k(t, 'UEQH')), S(k(t, 'JSQH'))) == (56, 504)


def reshi1(bez=None, M=104):
    """Длины в половинках см: b — короткая лежачей (длинная a), стоячая d × 3b; равенство деталей ⇒ a = 3b, d = b."""
    out = set()
    for b in range(1, M // 3 + 1):
        for a in ([3 * b] if bez != 0 else range(1, 41)):
            for d in ([b] if bez != 0 else range(1, 21)):
                W, H = a + 3 * d, 3 * b
                for v in range(1, M + 1):
                    # без данного об UE его длина любая: берём ту, при которой верно сравнение площадей
                    for u in ([a] if bez != 1 else [F(2 * W * H, 3 * v)]):
                        if not 0 < u < W: continue
                        if bez != 2 and 3 * u * v != 2 * W * H: continue
                        if bez != 3 and W + H + v != M: continue      # P = 2(W + H + v) половинок = W + H + v см
                        out.add((F(u + v), (u + W) * (H + v) / F(8)))
    return out


assert reshi1() == {(56, 504)}
for i, d in enumerate(('детали одинаковые', 'UE — длинная сторона детали', 'S(UEQH) = 2/3 S(JSWU)', 'P(JSWEQH) = 104')):
    n = reshi1(i)
    assert (56, 504) in n and len(n) > 1, d
    print(f'пример 1 без «{d}»: разных пар ответов {len(n)}')

# === Пример 2. Лежачая деталь l × m, стоячая n × q
t = dict(K=(0, 0), P=(30, 0), V=(30, 20), Z=(0, 20), F=(5, 5), N=(25, 5), R=(25, 15), T=(5, 15))
det = [(10 * i, j, 10, 5) for i in range(3) for j in (0, 15)] + [(0, 5, 5, 10), (25, 5, 5, 10)]
ukladka(det + [(5, 5, 20, 10)], (0, 0, 30, 20))
assert len(det) == 8 and {tuple(sorted(d[2:])) for d in det} == {(5, 10)}
assert S(k(t, 'KPVZ')) == 3 * S(k(t, 'FNRT')) and P(k(t, 'FNRT')) == 60
assert sum(d[2] * d[3] for d in det) == 2 * S(k(t, 'FNRT')) and S(k(t, 'KPVZ')) == 600 and {2 * (d[2] + d[3]) for d in det} == {30}


def reshi2(bez=None, M=60):
    out = set()
    for l in range(1, M + 1):
        for m in range(1, M + 1):
            for n, q in ([(m, l)] if bez != 0 else [(n, q) for n in range(1, 21) for q in range(1, 41)]):
                w = 3 * l - 2 * n
                if w <= 0: continue
                if bez != 2 and w + q != M: continue      # P = 2(w + q) половинок = w + q см
                if bez != 1 and 3 * l * (q + 2 * m) != 3 * w * q: continue
                out.add((F(l + m), F(3 * l * (q + 2 * m), 4)))
    return out


assert reshi2() == {(30, 600)}
for i, d in enumerate(('детали одинаковые', 'S(KPVZ) = 3 · S(FNRT)', 'P(FNRT) = 60')):
    n = reshi2(i)
    assert (30, 600) in n and len(n) > 1, d
    print(f'пример 2 без «{d}»: разных пар ответов {len(n)}')
print('ok: пример 1 — P(UEQH) = 56, S(JSQH) = 504; пример 2 — P(детали) = 30, S(KPVZ) = 600; решения единственны, лишних данных нет')
