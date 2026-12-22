"""Глава 8. Пример 1: 6 квадратов над 3 деталями, S(PGWT) = 360, P(NGWZ) = 56. Пример 2: 15 деталей 3 × 5, P = 120 и 64."""
from fractions import Fraction as F
def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def P(p):           # контуры, периметр которых нужен, идут вдоль осей
    d = [(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(p, p[1:] + p[:1])]
    assert all(0 in t for t in d)
    return sum(map(sum, d))
def pr(x, y, w, h):
    return [(x, y), (x, y + h), (x + w, y + h), (x + w, y)]
def pokrytie(det, cel):
    """Прямоугольники det лежат в прямоугольнике cel без наложений и дыр."""
    B = lambda q: (min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q))
    b, C = [B(q) for q in det], B(cel)
    assert all(C[0] <= q[0] and C[1] <= q[1] and q[2] <= C[2] and q[3] <= C[3] for q in b)
    assert all(min(p[2], q[2]) <= max(p[0], q[0]) or min(p[3], q[3]) <= max(p[1], q[1]) for i, p in enumerate(b) for q in b[:i])
    assert sum(map(S, det)) == S(cel)
    assert len({(q[2] - q[0], q[3] - q[1]) for q in b}) <= 2
g = [F(i, 4) for i in range(1, 241)]        # длины до 60 см с шагом 1/4

# ---------- пример 1
def e1(x, h):
    q = dict(P=(0, 0), N=(0, h), G=(0, h + x), E=(x, h), W=(6 * x, h + x), Z=(6 * x, h), T=(6 * x, 0))
    k = lambda s: [q[n] for n in s]
    det = [pr(2 * x * i, 0, 2 * x, h) for i in range(3)]
    kv = [pr(x * i, h, x, x) for i in range(6)]
    return k, det, kv, (S(k('PGWT')), P(k('NGWZ'))), (P(det[0]), S(k('PNET')))
k, det, kv, dano, otv = e1(F(4), F(11))
pokrytie(det + kv, k('PGWT')); pokrytie(kv, k('NGWZ'))
assert dano == (360, 56) and otv == (38, 154)
vse = [(x, h) + e1(x, h)[3:] for x in g for h in g]
assert [(x, h) for x, h, d, o in vse if d == (360, 56)] == [(4, 11)]
for i, v in enumerate((360, 56)):           # осталось одно данное — оба ответа не единственны
    m = {o for _, _, d, o in vse if d[i] == v}
    assert len({t[0] for t in m}) > 1 and len({t[1] for t in m}) > 1

# ---------- пример 2
def e2(x, h):
    det = [pr(x * i, h * j, x, h) for j in range(3) for i in range(5)]
    B, I, R = pr(0, 0, 5 * x, 3 * h), pr(x, h, 3 * x, h), pr(0, h, 5 * x, h)
    return det, B, I, (P(B), P(I)), (P(R), S(B))
det, B, I, dano, otv = e2(F(9), F(5))
pokrytie(det, B); pokrytie(det[6:9], I)
assert len(det) == 15 and dano == (120, 64) and otv == (100, 675)
vse = [(x, h) + e2(x, h)[3:] for x in g for h in g]
assert [(x, h) for x, h, d, o in vse if d == (120, 64)] == [(9, 5)]
for i, v in enumerate((120, 64)):
    m = {o for _, _, d, o in vse if d[i] == v}
    assert len({t[0] for t in m}) > 1 and len({t[1] for t in m}) > 1
print('ok: пример 1 — x = 4, h = 11, ответы 38 и 154; пример 2 — x = 9, h = 5, ответы 100 и 675; решения единственны, лишних данных нет')
