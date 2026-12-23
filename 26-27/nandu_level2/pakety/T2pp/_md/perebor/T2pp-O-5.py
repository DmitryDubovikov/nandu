"""T2pp-O-5: перебор стороны квадрата, высоты прямоугольника и катета RL с шагом 1/2 см; всё — по координатам."""
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def otvety(ploshchadi=True, perimetr=True, dlina=True, N2=120):
    """2s, 2h, 2t — удвоенные HN, NZ, RL. Возвращает множество (s, h, t, а, б)."""
    out = set()
    for s2 in range(1, N2):
        for h2 in ([64 - s2] if perimetr else range(1, N2)):            # P(HVZN) = 2 · (s + h) = 64
            if h2 <= 0: continue
            for t2 in ([112 - s2] if dlina else range(1, N2)):          # SL = s + t = 56
                if t2 <= 0 or ploshchadi and s2 * t2 != 4 * s2 * h2: continue
                s, h, t = F(s2, 2), F(h2, 2), F(t2, 2)
                H, N, R, D = (0, s), (s, s), (s, 0), (0, 0)
                V, Z, L = (0, s + h), (s, s + h), (s + t, 0)
                pr, tr, kv = S(H, V, Z, N), S(N, R, L), S(H, N, R, D)
                assert S(V, Z, N, L, D) == pr + tr + kv
                if ploshchadi:
                    assert tr == 2 * pr and s * t / 2 == 2 * (s * h)    # данное и первая формула
                out.add((s, h, t, kv, pr + tr + kv))
    return out


o = otvety()
assert o == {(24, 8, 32, 576, 1152)}, o
# точный вывод: t = 4h, s + h = 32, s + 4h = 56 ⇒ 3h = 24, решение одно и среди нецелых длин
h = F(56 - 32, 3); s = 32 - h
assert (s, h, 4 * h) == (24, 8, 32)
assert all(len(otvety(**{k: False})) > 1 for k in ('ploshchadi', 'perimetr', 'dlina'))
print('ok: HN = 24, NZ = 8, RL = 32; S(HVZN) = 192, S(NRL) = 384; а) S(HNRS) = 576, б) S(VZNLS) = 1152; ответ один, лишних данных нет')
