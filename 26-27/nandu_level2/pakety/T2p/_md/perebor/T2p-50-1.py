"""T2p-50-1: точки в координатах, каждое данное и ответ, единственность (длины с шагом 1/2 до 100 см, F на CE с шагом 1/60)."""
from fractions import Fraction as Q
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / Q(2)
nashli = []
A = (0, 0)
for ae2 in range(1, 201):
    for eb2 in range(1, 201):
        ae, eb = Q(ae2, 2), Q(eb2, 2)
        if 3 * ae != 2 * eb: continue
        B, E = (ae + eb, 0), (ae, 0)
        for ad2 in range(1, 201):
            D = (0, Q(ad2, 2))
            if D[1] != 3 * ae: continue
            for bc2 in range(1, 201):
                C = (B[0], Q(bc2, 2))
                if S(B, C, E) != 2 * S(A, D, E) or S(A, B, C, D) != 875: continue
                for t60 in range(1, 60):
                    t = Q(t60, 60)                     # EF = t · CE, FC = (1 − t) · CE
                    if 3 * t != 2 * (1 - t): continue
                    F = (E[0] + t * (C[0] - E[0]), t * C[1])
                    nashli.append((ae, eb, D[1], C[1], S(B, C, F), S(A, B, F, D)))
                    assert S(D, E, F) == 170
print([tuple(map(str, t)) for t in nashli])
assert nashli == [(10, 15, 30, 40, 180, 440)]

# Лишнее данное: без любого одного данного ответы (BC, S(BCF), S(ABFD)) перестают быть единственными.
# Форма чертежа задаётся при AE = 1, размер — площадью ABCD: k = (масштаб)²; вместо BC сравниваем BC², чтобы остаться в дробях.
def otvety(bez):
    r, doli = set(), [Q(i, 2) for i in range(1, 17)]
    for eb in (doli if bez == '3AE=2EB' else [Q(3, 2)]):
        for ad in (doli if bez == 'AD=3AE' else [Q(3)]):
            for bc in (doli if bez == 'BCE=2ADE' else [2 * ad / eb]):
                for t in ([Q(i, 10) for i in range(1, 10)] if bez == '3EF=2FC' else [Q(2, 5)]):
                    A, B, C, D, E = (0, 0), (1 + eb, 0), (1 + eb, bc), (0, ad), (1, 0)
                    F = (1 + t * eb, t * bc)
                    for s in ((500, 875, 1000) if bez == 'S(ABCD)' else (875,)):
                        k = s / S(A, B, C, D)
                        r.add((bc * bc * k, k * S(B, C, F), k * S(A, B, F, D)))
    return r
assert otvety('') == {(40 * 40, 180, 440)}
for d in ('3AE=2EB', 'AD=3AE', 'BCE=2ADE', '3EF=2FC', 'S(ABCD)'):
    n = len(otvety(d)); print('без', d, '— разных ответов:', n)
    assert n > 1
print('ok: единственное решение, BC = 40, S(BCF) = 180, S(ABFD) = 440; лишних данных нет')
