"""T2-O-3: точки в координатах, все данные и ответы, единственность; без любого одного данного ответов несколько.
Длины AC, AD, CD, сумма AB + BC и сумма DE + EA — с шагом 1/2 см (в программе — в половинах см)."""
def L(p, q):
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
def P(*p):
    return sum(L(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
eq = lambda u, v: abs(u - v) < 1e-7
def tochka(p, q, dp, dq):
    """Точка на расстоянии dp от p и dq от q, справа от направления p → q."""
    n = L(p, q); ex, ey = (q[0] - p[0]) / n, (q[1] - p[1]) / n
    t = (dp ** 2 - dq ** 2 + n ** 2) / (2 * n); k = (dp ** 2 - t ** 2) ** .5
    return p[0] + t * ex + k * ey, p[1] + t * ey - k * ex
def figura(ab, bc, cd, de, ea, ac, ad):
    """Точки ABCDE или None, если треугольника нет или пятиугольник не выпуклый."""
    for u, v, w in ((ab, bc, ac), (ac, cd, ad), (ad, de, ea)):
        if 2 * max(u, v, w) >= u + v + w: return None
    C, D = (0, 0), (cd, 0)
    A = tochka(D, C, ad, ac)
    T = A, tochka(A, C, ab, bc), C, D, tochka(D, A, de, ea)
    kr = [(T[(i + 1) % 5][0] - T[i][0]) * (T[(i + 2) % 5][1] - T[(i + 1) % 5][1]) -
          (T[(i + 1) % 5][1] - T[i][1]) * (T[(i + 2) % 5][0] - T[(i + 1) % 5][0]) for i in range(5)]
    return T if min(kr) > 1e-6 else None
def est(ac, ad, cd, s, t):
    """Выпуклый пятиугольник с такими длинами существует: делим AB + BC = s и DE + EA = t."""
    for i in range(1, 20):
        for j in range(1, 20):
            if figura(s * i / 20, s - s * i / 20, cd, t * j / 20, t - t * j / 20, ac, ad): return True
    return False

T = figura(13, 15, 14, 12, 17, 20, 20)
A, B, C, D, E = T
assert eq(L(A, C), L(A, D)) and eq(P(A, B, C), 48) and eq(P(A, C, D), 54) and eq(P(A, D, E), 49) and eq(P(A, B, C, D, E), 71)
assert eq(L(A, C), 20) and eq(P(A, B, C, D), 62)

def otvety(bez, skolko):
    """Разные ответы (AC, P(ABCD)), если убрать данное bez; хватит skolko штук."""
    out = set()
    R = range(1, 109)
    for ac in R:
        for ad in (R if bez == 'AC = AD' else [ac]):
            for cd in (R if bez == 'ACD' else [108 - ac - ad]):
                if not abs(ac - ad) < cd < ac + ad: continue
                S = [96 - ac] if bez != 'ABC' else ([142 - cd - (98 - ad)])
                for s in S:
                    t = 98 - ad if bez != 'ADE' else 142 - cd - s
                    if s <= ac or t <= ad: continue
                    if bez != 'ABCDE' and s + cd + t != 142: continue
                    otv = ac / 2, (s + cd + ad) / 2
                    if otv not in out and est(ac / 2, ad / 2, cd / 2, s / 2, t / 2):
                        out.add(otv)
                        if len(out) >= skolko: return out
    return out
vse = otvety(None, 10 ** 9)
print('все данные:', vse)
assert vse == {(20, 62)}
for d in ('AC = AD', 'ABC', 'ACD', 'ADE', 'ABCDE'):
    o = otvety(d, 3); print('без', d, sorted(o)); assert len(o) > 1
print('ok: единственное решение, AC = 20, P(ABCD) = 62, лишних данных нет')
