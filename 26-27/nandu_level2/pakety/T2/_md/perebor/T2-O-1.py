"""T2-O-1: AB, AC, BC, DB, BG с шагом 1/2 см; каждое данное и ответы — по координатам; ни одно данное не лишнее."""
L = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5
P = lambda *p: sum(L(p[i], p[(i + 1) % len(p)]) for i in range(len(p)))
eq = lambda u, v: abs(u - v) < 1e-7

DANNYE = {  # длины в половинах сантиметра
    'AB = AC': lambda ab, ac, bc, db, bg: ab == ac,
    '3AB = 4BC': lambda ab, ac, bc, db, bg: 3 * ab == 4 * bc,
    'AD = 2DB': lambda ab, ac, bc, db, bg: ab - db == 2 * db,
    'BG = DB': lambda ab, ac, bc, db, bg: bg == db,
    'P(ABC) = 99': lambda ab, ac, bc, db, bg: ab + ac + bc == 198,
}


def otvety(bez=None, stop=None):
    """Все пары ответов (периметр BCFG, AD), если данное bez убрать."""
    D = {k: v for k, v in DANNYE.items() if k != bez}
    out = set()
    for ab in range(1, 199):
        for bc in ([3 * ab // 4] if '3AB = 4BC' in D else range(1, 199)):
            for ac in ([ab] if 'AB = AC' in D else range(1, 199)):
                if not (ab + ac > bc and ab + bc > ac and ac + bc > ab): continue      # треугольник существует
                if 'P(ABC) = 99' in D and ab + ac + bc != 198: continue
                for db in ([ab // 3] if 'AD = 2DB' in D else range(1, ab)):
                    for bg in ([db] if 'BG = DB' in D else range(1, 61)):
                        t = (ab, ac, bc, db, bg)
                        if min(t) > 0 and all(g(*t) for g in D.values()):
                            out.add((bc + bg, (ab - db) / 2))
                            if stop and len(out) >= stop: return out
    return out


assert otvety() == {(78, 24)}, otvety()
for k in DANNYE:
    assert len(otvety(k, 2)) > 1, 'лишнее данное: ' + k

# фигура по координатам: B = (0, 0), BC горизонтальна
B, C, G, F = (0, 0), (27, 0), (0, -12), (27, -12)
A = (13.5, (36 ** 2 - 13.5 ** 2) ** .5)
D = (A[0] / 3, A[1] / 3)
assert eq(L(A, B), 36) and eq(L(A, C), 36) and eq(3 * L(A, B), 4 * L(B, C))
assert eq(L(A, D) + L(D, B), L(A, B)) and eq(L(A, D), 2 * L(D, B)) and eq(L(B, G), L(D, B))
assert eq(P(A, B, C), 99) and eq(P(B, C, F, G), 78) and eq(L(A, D), 24)
print('ok: единственное решение, P(BCFG) = 78, AD = 24; лишних данных нет')
