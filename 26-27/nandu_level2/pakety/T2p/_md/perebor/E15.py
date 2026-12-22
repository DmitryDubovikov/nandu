"""Глава 15: точки в координатах, данные и ответы, единственность (длины с шагом 1 см до 24 см); каждое данное нужно: без него ответ не единственный."""
from fractions import Fraction as F
from itertools import product
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
def peresech(p, q, r, s):                              # точка пересечения прямых pq и rs
    d1, d2 = (q[0] - p[0], q[1] - p[1]), (s[0] - r[0], s[1] - r[1])
    t = ((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0]) / F(d1[0] * d2[1] - d1[1] * d2[0])
    return p[0] + t * d1[0], p[1] + t * d1[1]
def otvety(A, B, C, D, E):
    O = peresech(A, C, D, E)
    return S(A, E, O), S(E, B, C, O)
DANO = {'AE = CD': lambda ab, e, cd, ad: e == cd, 'AB = 18': lambda ab, e, cd, ad: ab == 18,
        'AB = 6EB': lambda ab, e, cd, ad: ab == 6 * (ab - e), 'AD = 12': lambda ab, e, cd, ad: ad == 12}
def nashli(bez=None):
    usl = [g for n, g in DANO.items() if n != bez]
    return {otvety((0, 0), (ab, 0), (cd, ad), (0, ad), (e, 0))
            for ab, e, cd, ad in product(range(1, 25), repeat=4) if e < ab and all(g(ab, e, cd, ad) for g in usl)}
assert nashli() == {(45, 63)}, nashli()
for n in DANO:
    k = nashli(n)
    print(f'без «{n}»: разных ответов {len(k)}')
    assert len(k) > 1
# без перпендикулярности: AD и CD по-прежнему 12 и 15, но наклонены (направления 3 : 4 : 5)
A, B, E = (0, 0), (18, 0), (15, 0)
naklon = {'CD ⊥ AD': otvety(A, B, (12, 21), (0, 12), E),
          'AB ⊥ AD': otvety(A, B, (F(36, 5) + 12, F(48, 5) - 9), (F(36, 5), F(48, 5)), E)}
for n, k in naklon.items():
    print(f'без «{n}»: например', *map(str, k))
    assert k != (45, 63)
print('ok: единственное решение, S(AEO) = 45, S(EBCO) = 63, каждое данное нужно')
