"""Глава 4: точки в координатах, каждое данное и каждый ответ, единственность решения. Свободные длины — по сетке 1/2 см до 120 см."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
setka = lambda l: (F(i, 2) for i in range(1, int(2 * l)))      # точка строго внутри отрезка длины l, шаг 1/2
# Пример 1: ABCD, AB = 2BC, P = 180; K на AD, KD = 5AK; L на AB, AL = 2LB; M — середина BC
n1 = []
for i in range(1, 241):
    for j in range(1, 241):
        w, h = F(i, 2), F(j, 2)
        if w != 2 * h or 2 * (w + h) != 180: continue
        for k in setka(h):
            if h - k != 5 * k: continue
            for l in setka(w):
                if l != 2 * (w - l): continue
                for m in setka(h):
                    if m != h - m: continue
                    A, B, C, D, K, L, M = (0, 0), (w, 0), (w, h), (0, h), (0, k), (l, 0), (w, m)
                    assert S(K, L, M, C) == S(A, B, C, D) - S(A, K, L) - S(L, B, M) - S(K, D, C)
                    n1.append((w, h, S(K, D, C), S(K, L, M, C)))
print([tuple(map(str, t)) for t in n1])
assert n1 == [(60, 30, 750, 800)]
# Пример 2: ABCD и BEFG рядом, 7AB = 5BE, AE = 2BC, BC = 2CG, KD = 2AK, EN = 8FN, S(ABCD) = 480
n2 = []
for i in range(1, 241):
    for j in range(1, 241):
        ab, be = F(i, 2), F(j, 2)
        if 7 * ab != 5 * be: continue
        for q in range(1, 241):
            bc = F(q, 2)
            if ab + be != 2 * bc or ab * bc != 480: continue
            for r in range(1, 241):
                cg = F(r, 2)
                if bc != 2 * cg: continue
                H, W = bc + cg, ab + be
                for k in setka(bc):
                    if bc - k != 2 * k: continue
                    for n in setka(H):
                        if n != 8 * (H - n): continue
                        A, B, E, Fv, G, K, N, Hv = (0, 0), (ab, 0), (W, 0), (W, H), (ab, H), (0, k), (W, n), (0, H)
                        assert S(A, B, (ab, bc), (0, bc)) == 480
                        assert S(K, G, N) == S(A, E, Fv, Hv) - S(A, E, N, K) - S(Hv, K, G) - S(G, Fv, N)
                        ugly = [(p[0] - v[0]) * (q_[0] - v[0]) + (p[1] - v[1]) * (q_[1] - v[1]) for v, p, q_ in ((K, G, N), (G, K, N), (N, K, G))]
                        assert 0 not in ugly          # у KGN нет прямого угла
                        n2.append((ab, be, bc, cg, 2 * (be + H), S(K, G, N)))
print([tuple(map(str, t)) for t in n2])
assert n2 == [(20, 28, 24, 12, 128, 432)]
print('ok: пример 1 — S(KDC) = 750, S(KLMC) = 800; пример 2 — P(BEFG) = 128, S(KGN) = 432; решения единственны')
# Лишних данных нет: данные линейны в кирпичах ⇒ меняем одно данное, остальные держим, и хотя бы один ответ обязан измениться
def otv1(r=2, k=5, l=2, m=1, P=180):
    h = F(P, 2) / (r + 1); w = r * h
    K, L, M = (0, h / (k + 1)), (w * l / (l + 1), 0), (w, h * m / (m + 1))
    return S(K, (0, h), (w, h)), S(K, L, M, (w, h))
def otv2(q=F(7, 5), a=2, c=2, k=2, n=8, S0=480):      # площади — в долях квадрата кирпича, периметр сравниваем в квадрате
    ab = F(1); W = ab + q; bc = W / a; H = bc + bc / c
    t = F(S0) / (ab * bc)
    return (2 * (q + H)) ** 2 * t, S((0, bc / (k + 1)), (ab, H), (W, H * n / (n + 1))) * t
assert otv1() == (750, 800) and otv2() == (128 ** 2, 432)
for i in dict(r=3, k=4, l=3, m=2, P=200).items(): assert otv1(**dict([i])) != otv1(), i
for i in dict(q=F(3, 2), a=3, c=3, k=3, n=7, S0=500).items(): assert otv2(**dict([i])) != otv2(), i
print('ok: без любого одного данного ответы не единственны')
