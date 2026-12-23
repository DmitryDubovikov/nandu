"""T2pp-70-1: каждое данное, каждая промежуточная площадь и ответ; ответ один на разных фигурах; без параллельности — не один."""
import json, os, re
from fractions import Fraction as F


def S(*p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def dannye(P, Q, R, T, E, F_):
    """Все данные, кроме параллельности и числа 56."""
    dl2 = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    return (S(P, E, R) == 0 == S(P, F_, T) and dl2(Q, R) == 4 * dl2(F_, T)
            and S(P, E, T) == F(2, 3) * S(E, R, T) and S(P, E, F_) == F(5, 2) * S(E, F_, T))


def figura(k, rx, nakl=(F(1), F(0)), t=F(2, 5), q=F(5, 7)):
    """P = (0, 0), PT = 7k по оси x, E = P + t·PR, F = P + q·PT, QR = 2·FT вдоль единичного вектора nakl; высота R — из S(PQE) = 56."""
    u, v = nakl
    qr = 2 * (1 - q) * 7 * k
    h = (112 / (t * qr) + rx * v) / u
    P, T, R = (F(0), F(0)), (7 * k, F(0)), (rx, h)
    return P, (rx - qr * u, h - qr * v), R, T, (t * rx, t * h), (q * 7 * k, F(0))


def otvety(P, Q, R, T, E, F_):
    return S(Q, R, T, E), S(E, F_, T, R), S(P, Q, E, F_), S(P, Q, R, T)


vyp = lambda *p: len({((p[(i + 1) % 4][0] - p[i][0]) * (p[(i + 2) % 4][1] - p[(i + 1) % 4][1])
                       - (p[(i + 1) % 4][1] - p[i][1]) * (p[(i + 2) % 4][0] - p[(i + 1) % 4][0])) > 0 for i in range(4)}) == 1
n, otv = 0, set()
for k in map(F, (1, 2, 3, 5)):
    for i in range(-10, 30):
        f = P, Q, R, T, E, F_ = figura(k, F(i, 2))
        if not vyp(P, Q, R, T):
            continue
        n += 1
        assert dannye(*f) and Q[1] == R[1] and S(P, Q, E) == 56
        assert (S(Q, E, R), S(P, Q, R), S(P, R, T), S(P, E, T), S(E, R, T), S(P, E, F_), S(E, F_, T)) == (84, 140, 245, 98, 147, 70, 28)
        assert S(P, Q, E) + S(Q, E, R) + S(P, E, F_) + S(E, F_, T) + S(E, R, T) == S(P, Q, R, T)
        otv.add(otvety(*f))
assert otv == {(231, 175, 126, 385)} and n > 50
# места E на PR и F на PT определены данными однозначно
godny = [(t, q) for t in (F(i, 40) for i in range(1, 40)) for q in (F(j, 42) for j in range(1, 42)) if dannye(*figura(F(2), F(9), t=t, q=q))]
assert godny == [(F(2, 5), F(5, 7))]
# без параллельности: QR наклонена, прочие данные те же, ответы другие
bez = []
for z in (1, -1):
    f = figura(F(3), F(18), (F(24, 25), z * F(7, 25)))
    assert dannye(*f) and S(f[0], f[1], f[4]) == 56 and vyp(*f[:4])
    bez.append(otvety(*f))
assert len({b for b in bez} | otv) == 3
# рисунок условия построен по тем же отношениям
vis = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2pp-70-1.vis.json')))
ris = vis['г) Чему равна площадь PQRT?']
tch = {b: (float(x), float(y)) for x, y, b in re.findall(r"<circle cx='([\d.]+)' cy='([\d.]+)'[^>]*/><text[^>]*>(\w)</text>", ris)}
pl = lambda s: float(S(*[(F(tch[c][0]), F(tch[c][1])) for c in s]))
bl = lambda a, b: abs(a / b - 1) < .005
assert tch['Q'][1] == tch['R'][1] and tch['P'][1] == tch['T'][1] == tch['F'][1] and pl('PER') < .5
assert bl(tch['R'][0] - tch['Q'][0], 2 * (tch['T'][0] - tch['F'][0])) and bl(pl('PET') * 3, pl('ERT') * 2) and bl(pl('PEF') * 2, pl('EFT') * 5)
print(f'ok: ответы 231, 175, 126, 385 на {n} фигурах; без параллельности:', *(tuple(round(float(x), 1) for x in b) for b in bez))
