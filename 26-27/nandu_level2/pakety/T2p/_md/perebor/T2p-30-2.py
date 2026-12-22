"""T2p-30-2: точки в координатах, каждое данное и ответ, единственность (целые длины до 80 см);
лишних данных нет: без любого одного данного есть второй чертёж с другим ответом (прямые углы при B и C заложены в координаты)."""
from fractions import Fraction as F
def S(*p):
    return F(abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))), 1) / 2
def tochki(ab, cd, bc, cg, eb, bf):
    return dict(A=(ab, 0), B=(0, 0), C=(0, bc), D=(cd, bc), E=(eb, 0), F=(0, bf), G=(cg, bc))
DAN = {'AB = 2CD': lambda ab, cd, bc, cg, eb, bf: ab == 2 * cd,
       'S(ABCD) = 864': lambda ab, cd, bc, cg, eb, bf: S((ab, 0), (0, 0), (0, bc), (cd, bc)) == 864,
       'CG = 3DG': lambda ab, cd, bc, cg, eb, bf: cg == 3 * (cd - cg),
       'BC = 3CG': lambda ab, cd, bc, cg, eb, bf: bc == 3 * cg,
       'AE = 3EB': lambda ab, cd, bc, cg, eb, bf: ab - eb == 3 * eb,
       'BF = CD': lambda ab, cd, bc, cg, eb, bf: bf == cd}
def otvet(*dl):
    P = tochki(*dl); s = lambda n: S(*(P[q] for q in n))
    assert s('EFG') == s('EBCG') - s('EBF') - s('FCG')
    return dl[0], s('EFG')
vse, N = set(), 80
for ab in range(1, N + 1):
    for cd in range(1, N + 1):
        if ab != 2 * cd: continue
        for bc in range(1, N + 1):
            for cg in range(1, cd):
                if bc != 3 * cg: continue
                for eb in range(1, ab):
                    if ab - eb != 3 * eb: continue
                    for bf in range(1, bc):
                        if all(d(ab, cd, bc, cg, eb, bf) for d in DAN.values()): vse.add(otvet(ab, cd, bc, cg, eb, bf))
print([tuple(map(str, t)) for t in vse])
assert vse == {(32, 176)}
v = F(192, 11)                       # без «CG = 3DG»: CG · CD = 192, берём CG = 11
w = F(1728, 1) / F(81, 2) - 18       # без «AB = 2CD»: берём CD = 18, BC = 81/2, тогда AB = 1728 : BC − CD
DRUGOY = {'AB = 2CD': (w, 18, F(81, 2), F(27, 2), w / 4, 18), 'S(ABCD) = 864': (16, 8, 18, 6, 4, 8),
          'CG = 3DG': (2 * v, v, 33, 11, v / 2, v), 'BC = 3CG': (36, 18, 32, F(27, 2), 9, 18),
          'AE = 3EB': (32, 16, 36, 12, 10, 16), 'BF = CD': (32, 16, 36, 12, 8, 20)}
for n, dl in DRUGOY.items():
    dl = tuple(map(F, dl)); ab, cd, bc, cg, eb, bf = dl
    assert 0 < cg < cd and 0 < eb < ab and 0 < bf < bc
    assert not DAN[n](*dl) and all(d(*dl) for m, d in DAN.items() if m != n), n
    r = otvet(*dl); print(f'без «{n}»:', *r); assert r != (32, 176), n
print('ok: единственное решение, AB = 32, S(EFG) = 176; лишних данных нет')
