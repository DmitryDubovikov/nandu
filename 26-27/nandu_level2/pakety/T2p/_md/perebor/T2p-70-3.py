"""Задача T2p-70-3: точки в координатах, каждое данное и ответ, единственность решения, нет лишних данных.
w = AB, v = BC, u = CE, q = KC, h — расстояние от G до прямой BE; высота G над FE (gy) на ответы не влияет."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def proverka(w, v, u, q, h, gy):
    """Пять данных (да/нет) и три ответа."""
    A, B, C, D, E, f, K, G = (0, 0), (w, 0), (w, v), (0, v), (w, v + u), (0, v + u), (w - q, v), (w + h, v + u + gy)
    dano = (3 * w == 4 * v, w - q == 4 * q, S(f, K, E) == 3 * S(A, K, C), S(C, E, G) == 234, S(A, B, G, E, f) == 2544)
    return dano, (2 * (w + v + u), S(A, K, B), S(A, B, G, C))

# единственность: AB с шагом 1/2 до 80, KC — 1/10, CE — 1/2 до 100, h — из площади CEG
nashli = set()
for w2 in range(1, 161):
    w = F(w2, 2); v = 3 * w / 4
    for q10 in range(1, 5 * w2):
        q = F(q10, 10)
        if w - q != 4 * q: continue
        for u2 in range(1, 201):
            u = F(u2, 2); h = F(468) / u
            for gy in (1, 6, 20):
                d, o = proverka(w, v, u, q, h, gy)
                if all(d): nashli.add((w, v, u, q, h) + o)
print([tuple(map(str, t)) for t in nashli])
assert nashli == {(40, 30, 18, 8, 26, 176, 600, 990)}

# без любого одного данного есть другой чертёж с другими ответами
# данные 2 и 3 связывают только KC: чертёж ищем по сетке из w · (v + u) + 234 + 234 · v : u = 2544
drugie = {0: (60, 20, 12, 12, 39), 3: (30, F(45, 2), F(27, 2), 6, F(244, 3)), 4: (20, 15, 9, 4, 52)}
for w2 in range(1, 240):
    w = F(w2, 4); v = 3 * w / 4
    for u4 in range(1, 1200):
        u = F(u4, 4)
        if (w, u) != (40, 18) and w * (v + u) + 234 + 234 * v / u == 2544:
            if 4 * u / 9 < w: drugie.setdefault(1, (w, v, u, 4 * u / 9, 468 / u))
            drugie.setdefault(2, (w, v, u, w / 5, 468 / u))
assert sorted(drugie) == [0, 1, 2, 3, 4]
for i, t in sorted(drugie.items()):
    d, o = proverka(*map(F, t), 6)
    print('без данного', i + 1, [str(z) for z in t], '→', [str(z) for z in o])
    assert [k for k in range(5) if not d[k]] == [i] and o != (176, 600, 990)
print('ok: единственное решение, P(ABEF) = 176, S(AKB) = 600, S(ABGC) = 990; лишних данных нет')
