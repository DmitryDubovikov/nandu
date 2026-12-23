"""Глава 8: точки в координатах, каждое данное, каждая площадь решения и оба ответа; единственность и нужность каждого данного."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def fig(be, ec, ch, w, ap, aq):
    """ABCD: AB = w, BC = be + ec; квадрат EFGH справа от прямой BC, C внутри EH, EH = ec + ch."""
    h, s = be + ec, ec + ch
    return dict(A=(0, 0), B=(w, 0), C=(w, h), D=(0, h), E=(w, be), H=(w, be + s), F=(w + s, be), G=(w + s, be + s),
                P=(0, ap), Q=(aq, 0), K=(w + s, 0), T=(0, be + s))
s_ = lambda f, n: S(*(f[c] for c in n))
otv = lambda f: (s_(f, 'PQC') / s_(f, 'ABCD'), s_(f, 'PQG'))
# единственность: стороны перебираем с шагом 1/2 см, каждое данное — фильтр
N = []
pol = lambda m: (F(i, 2) for i in range(1, 2 * m))
for be in pol(41):
    for ec in pol(41):
        if ec != 2 * be: continue
        for ch in pol(41):
            if ec != ch or 4 * (ec + ch) != 64: continue
            for w in pol(81):
                if w != 2 * (ec + ch): continue
                for ap in pol(int(be + ec)):
                    if ap != 2 * (be + ec - ap): continue
                    for aq in pol(int(w)):
                        if aq == 3 * (w - aq): N.append((be, ec, ch, w, ap, aq))
assert N == [(4, 8, 8, 32, 8, 24)], N
f = fig(*N[0]); x = 4
for n, k in dict(ABCD=24, APQ=6, QBC=3, PDC=4, PQC=11, AKGT=60, QKG=15, PTG=18, PQG=21).items():
    assert s_(f, n) == k * x * x, n
assert otv(f) == (F(11, 24), 336)
assert 4 * (f['F'][0] - f['E'][0]) == 64
# PG пересекает DC и проходит выше C; C внутри PQG; прямых углов у PQC и PQG нет
ypg = f['P'][1] + F(f['G'][1] - f['P'][1], f['G'][0]) * f['C'][0]
assert ypg > f['C'][1]
assert s_(f, 'PQC') + s_(f, 'PCG') + s_(f, 'QCG') == s_(f, 'PQG')
sk = lambda v, p, q: (p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])
for t in ('PQC', 'PQG'):
    a, b, c = (f[i] for i in t)
    assert 0 not in (sk(a, b, c), sk(b, a, c), sk(c, a, b))
# каждое данное нужно: меняем одно отношение, остальные держим — меняется хотя бы один ответ
def par(r=2, c=1, m=2, p=2, q=3, P0=64):
    s = F(P0, 4); ec = s * c / (c + 1); be = ec / r; w = m * s; h = be + ec
    return otv(fig(be, ec, s - ec, w, h * p / (p + 1), w * q / (q + 1)))
assert par() == (F(11, 24), 336)
for i in dict(r=3, c=2, m=3, p=3, q=2, P0=80).items():
    assert par(**dict([i])) != par(), i
print('ok: а) S(PQC) : S(ABCD) = 11/24, б) S(PQG) = 336; решение единственно, каждое данное нужно')
