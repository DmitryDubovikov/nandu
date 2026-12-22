"""T2-O-2: точки в координатах, все данные и ответы; AB, BC, CE, DE перебираются с шагом 1/2 см."""
def L(p, q):
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
def P(*p):
    return sum(L(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
eq = lambda u, v: abs(u - v) < 1e-7

def resheniya(d6=True, ce_bc=True, de_bc=True, d76=True, N=80):
    """Все (ab, bc, ce, de) в см, при которых треугольник CDE есть и включённые данные верны."""
    out = []
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            ab, bc = i / 2, j / 2
            if d6 and ab != bc + 6:
                continue
            for ce in ([bc] if ce_bc else [k / 2 for k in range(1, N + 1)]):
                for de in ([bc] if de_bc else [k / 2 for k in range(1, N + 1)]):
                    if abs(ce - de) < ab < ce + de and (not d76 or ab + 2 * bc + ce + de == 76):
                        out.append((ab, bc, ce, de))
    return out

def otvety(ab, bc, ce, de):
    A, B, C, D = (0, 0), (ab, 0), (ab, bc), (0, bc)
    x = (de ** 2 - ce ** 2 + ab ** 2) / (2 * ab)
    E = (x, bc + (de ** 2 - x ** 2) ** .5)
    assert eq(L(C, E), ce) and eq(L(D, E), de) and E[1] > bc       # E снаружи, над CD
    assert eq(P(A, B, C, E, D), ab + 2 * bc + ce + de)
    return round(P(A, B, C, D), 6), round(P(C, D, E), 6)

R = resheniya()
assert R == [(20, 14, 14, 14)], R
assert otvety(*R[0]) == (68, 48)
for bez in ('d6', 'ce_bc', 'de_bc', 'd76'):                        # без любого данного ответов несколько
    O = [otvety(*r) for r in resheniya(**{bez: False})]
    assert len({o[0] for o in O}) > 1 and len({o[1] for o in O}) > 1, bez
print('ok: единственное решение AB = 20, BC = CE = DE = 14; P(ABCD) = 68, P(CDE) = 48; лишних данных нет')
