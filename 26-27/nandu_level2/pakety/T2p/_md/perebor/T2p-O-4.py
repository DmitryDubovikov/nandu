"""T2p-O-4: точки в координатах, все данные и ответы; единственность (BC с шагом 1/100 до 200 см);
лишних данных нет: без любого одного данного ответы не определены (длины с шагом 1/2 до 40 см)."""
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
eq = lambda u, v: abs(u - v) < 1e-7


def chert(w, h, e, b, g):
    """(S(EFG), P(ABCD), S(AEGD)) при AB = w, BC = h, AE = e, BF = b, CG = g; None, если точка не внутри стороны."""
    if not (0 < e < w and 0 < b < h and 0 < g < w): return None
    A, B, C, D, E, F, G = (0, 0), (w, 0), (w, h), (0, h), (e, 0), (w, b), (w - g, h)
    s = S(E, F, G)
    assert eq(s, S(A, B, C, D) - S(E, B, F) - S(F, C, G) - S(A, E, G, D))
    return s, 2 * (w + h), S(A, E, G, D)


nashli = [(i / 100, *r[1:]) for i in range(1, 20001) if (r := chert(24, i / 100, 10, 6, 8)) and eq(r[0], 94)]
print(nashli)
assert nashli == [(16, 80, 208)]

DANO = {'AB': 24, 'AE': 10, 'BF': 6, 'CG': 8}
pol = [i / 2 for i in range(1, 81)]
for bez in [*DANO, 'S(EFG)']:
    otv = set()
    for t in (pol if bez in DANO else [0]):
        d = {**DANO, bez: t}
        for h in pol:
            r = chert(d['AB'], h, d['AE'], d['BF'], d['CG'])
            if r and (bez == 'S(EFG)' or eq(r[0], 94)): otv.add(r[1:])
    print('без', bez, '— разных пар ответов:', len(otv))
    assert len({p for p, _ in otv}) > 1 and len({q for _, q in otv}) > 1
print('ok: единственное решение, BC = 16, P(ABCD) = 80, S(AEGD) = 208, лишних данных нет')
