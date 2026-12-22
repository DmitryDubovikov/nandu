"""Глава 14: точки в координатах, каждое данное и ответ, единственность (длины с шагом 1 см до 100 см; F — по сетке).
Затем каждое данное убирается по одному: ответов обязано стать несколько."""
def S2(*p):                                            # удвоенная площадь
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))))
def otvety(bez=None, N=100):
    out = set()
    for w in range(1, N + 1):
        for h in range(1, N + 1):
            if bez != '3AB = 5BC' and 3 * w != 5 * h: continue
            for e in range(1, w):
                if bez != 'EB = 2AE' and w - e != 2 * e: continue
                for g in range(1, N + 1):              # CG
                    if bez != 'BC = 3CG' and h != 3 * g: continue
                    A, B, D, E, G = (0, 0), (w, 0), (0, h), (e, 0), (w, h + g)
                    if bez != 'S(EBG) = 540' and S2(E, B, G) != 1080: continue
                    if bez == 'AEGF — параллелограмм':
                        Fs = [(x, y) for x in range(1, w) for y in range(h + 1, h + g + 1)]
                    else:                              # AE ∥ FG и AF ∥ EG
                        Fs = [(x, h + g) for x in range(-w, 2 * w + 1) if x * (G[1] - E[1]) == (h + g) * (G[0] - E[0])]
                        assert len(Fs) == 1 and G[0] - Fs[0][0] == e      # FG = AE
                    for P in Fs: out.add((e, S2(A, D, P) / 2))
    return out
r = otvety()
print(r)
assert r == {(15, 405)}
for d in ('3AB = 5BC', 'EB = 2AE', 'BC = 3CG', 'AEGF — параллелограмм', 'S(EBG) = 540'):
    n = len(otvety(d)); print(f'без «{d}»: ответов {n}')
    assert n > 1
print('ok: единственное решение, FG = 15, S(ADF) = 405; каждое данное нужно')
