"""T2-O-7: чертёж в координатах, данные и ответы; AB, BC, AC с шагом 1/2 см: ответы однозначны, оба данных нужны."""
def L(p, q): return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
def P(*p): return sum(L(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
eq = lambda u, v: abs(u - v) < 1e-7

def tochki(ab, bc, ac):
    xa = (ab ** 2 + bc ** 2 - ac ** 2) / (2 * bc)
    ya = (ab ** 2 - xa ** 2) ** .5
    A, B, C = (xa, ya), (0, 0), (bc, 0)
    return A, B, C, (bc + ya, bc - xa), (xa + ya, ya + bc - xa)      # квадрат по другую сторону от AC, чем B

A, B, C, D, E = tochki(15, 12, 13)
assert eq(L(A, B), 15) and eq(L(B, C), 12) and eq(L(A, C), 13)
assert all(eq(L(p, q), 13) for p, q in ((C, D), (D, E), (E, A))) and eq(L(A, D), L(C, E))     # ACDE — квадрат
z = lambda p: (C[0] - A[0]) * (p[1] - A[1]) - (C[1] - A[1]) * (p[0] - A[0])
assert z(B) * z(D) < 0 and z(B) * z(E) < 0
assert eq(P(A, B, C), 40) and eq(P(A, B, C, D, E), 66)

vse, bez1, bez2 = set(), set(), set()
for i in range(1, 80):
    for j in range(1, 80):
        for k in range(1, 80):
            ab, bc, ac = i / 2, j / 2, k / 2
            if not (ab + bc > ac and ab + ac > bc and bc + ac > ab):
                continue
            d1, d2 = ab + bc + ac == 40, ab + bc + 3 * ac == 66
            if not (d1 or d2):
                continue
            t = tochki(ab, bc, ac)
            assert eq(P(*t[:3]), ab + bc + ac) and eq(P(*t), ab + bc + 3 * ac)
            o = (4 * ac, ab + bc)
            if d1 and d2: vse.add(o)
            if d2: bez1.add(o)
            if d1: bez2.add(o)
assert vse == {(52, 27)} and len(bez1) > 1 and len(bez2) > 1
print('ok: P(ACDE) = 52, AB + BC = 27; без любого из двух периметров ответов несколько')
