"""T4-O-6: горка из шести апельсинов. Решение прямо по условию: связи соседей и сумма."""
from fractions import Fraction as F

SUM = 575
P = [(r, i) for r in range(3) for i in range(r + 1)]     # ряд r сверху, место i слева
UL = [((r, i), (r - 1, i - 1)) for r, i in P if (r - 1, i - 1) in P]   # апельсин и тот, что над ним слева
DL = [((r, i), (r + 1, i)) for r, i in P if (r + 1, i) in P]           # апельсин и тот, что под ним слева
assert len(UL) == len(DL) == 3


def ok(v):
    return all(v[p] == 2 * v[q] for p, q in UL) and all(3 * v[p] == v[q] for p, q in DL)


# 1) перебор натуральных цен: место за местом, каждое число от 1 до 575, связи проверяются сразу
sols = []
def go(k, v):
    if sum(v.values()) + len(P) - k > SUM:
        return
    if k == len(P):
        if sum(v.values()) == SUM and ok(v):
            sols.append(tuple(v[p] for p in P))
        return
    for n in range(1, SUM + 1):
        w = {**v, P[k]: n}
        if (all(w[p] == 2 * w[q] for p, q in UL if p in w and q in w)
                and all(3 * w[p] == w[q] for p, q in DL if p in w and q in w)):
            go(k + 1, w)
go(0, {})
print('заполнения (верх | середина | низ):', sols)
assert sols == [(23, 69, 46, 207, 138, 92)]

# 2) однозначность и для дробных цен: ранг системы из 7 уравнений равен 6
M = []
for p, q in UL:
    M.append([F((s == p) - 2 * (s == q)) for s in P] + [F(0)])
for p, q in DL:
    M.append([F(3 * (s == p) - (s == q)) for s in P] + [F(0)])
M.append([F(1)] * 6 + [F(SUM)])
rk = 0
for c in range(7):
    piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
    if piv is None:
        continue
    M[rk], M[piv] = M[piv], M[rk]
    M[rk] = [a / M[rk][c] for a in M[rk]]
    for i in range(len(M)):
        if i != rk:
            M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[rk])]
    rk += 1
    if c == 5:
        rank_left = rk
print('ранг слева', rank_left, '| ранг с правой частью', rk)
assert rank_left == rk == 6 and tuple(M[i][6] for i in range(6)) == sols[0]

# 3) строки «Дано» и первая формула
K = (1, 3, 2, 9, 6, 4)
x = sols[0][0]
assert x == min(sols[0]) and all(v == k * x for v, k in zip(sols[0], K)) and ok(dict(zip(P, K)))
assert [n for n in range(1, SUM + 1) if n + (3*n + 2*n) + (9*n + 6*n + 4*n) == SUM] == [x]
print('кратности', K, '| их сумма', sum(K), '| x =', x)
print('OK')
