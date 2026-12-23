"""Глава 7: каждое данное и ответ по координатам; единственность — перебор точек E, G, F и стороны LM при разных KL."""
from fractions import Fraction as F
def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)
otvety = set()
for w in (6, 9, 12, 30):                      # KL в см; шаг сетки перебора — KL/12, это половина кирпича
    st = F(w, 12)
    nashli = []
    for e in range(1, 12):                    # E на KL
        for g in range(1, 12):                # G на MN, NG = g шагов
            for h in range(2, 37):            # LM
                for t in range(1, h):         # LF
                    KE, NG, LM, LF = e * st, g * st, h * st, t * st
                    MG, FM = w - NG, LM - LF
                    if w == 3 * KE and NG == MG and LF == MG and FM == KE:
                        nashli.append((KE, NG, LM, LF))
    assert len(nashli) == 1, nashli
    KE, NG, LM, LF = nashli[0]
    x = F(w, 6)
    assert (KE, w - KE, NG, LF, LM - LF, LM) == (2 * x, 4 * x, 3 * x, 3 * x, 2 * x, 5 * x)
    K, L, M, N, E, f, G = (0, 0), (w, 0), (w, LM), (0, LM), (KE, 0), (w, LF), (NG, LM)
    c, a, b = S(K, L, M, N), S(E, L, f), S(K, E, G, N)
    assert (c, a, b) == (30 * x * x, 6 * x * x, 25 * x * x / 2)
    otvety.add((a / c, b / c))
assert otvety == {(F(1, 5), F(5, 12))}
print('ok: при KL = 6, 9, 12, 30 точки единственны; S(ELF) : S(KLMN) = 1/5, S(KEGN) : S(KLMN) = 5/12')
