"""T2ppp-70-1: покрытие без дыр, равенство деталей, ответы по координатам, единственность, лишних данных нет."""
import json, os, re
from fractions import Fraction as F


def S(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / F(2)


def dl2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def figura(m, w):
    """m = GD — сторона маленького квадрата, w = DE — сторона пятиугольника на стороне GKVZ.
    Крыша пятиугольника — две стороны больших квадратов под углом 90°, поэтому её высота w / 2."""
    m, w = F(m), F(w)
    h = w / 2
    W, H = 2 * m + 3 * w, 2 * m + 2 * w
    niz = [[(m + i * w, F(0)), (m + (i + 1) * w, F(0)), (m + (i + 1) * w, m), (m + i * w + h, m + h), (m + i * w, m)] for i in range(3)]
    lev = [[(F(0), m + j * w), (F(0), m + (j + 1) * w), (m, m + (j + 1) * w), (m + h, m + j * w + h), (m, m + j * w)] for j in range(2)]
    pyat = niz + [[(x, H - y) for x, y in P] for P in niz] + lev + [[(W - x, y) for x, y in P] for P in lev]
    romb = lambda i, j: [(m + i * h, m + j * h - h), (m + i * h + h, m + j * h), (m + i * h, m + j * h + h), (m + i * h - h, m + j * h)]
    zak = [romb(i, j) for i in (2, 4) for j in (1, 3)]
    bel = [romb(i, 2) for i in (1, 3, 5)]
    mal = [[(a, b), (a + m, b), (a + m, b + m), (a, b + m)] for a in (F(0), W - m) for b in (F(0), H - m)]
    T = dict(G=(F(0), H), K=(W, H), V=(W, F(0)), Z=(F(0), F(0)), D=(m, H), E=(m + w, H), R=(W, m + w), N=(m + w, F(0)), L=(F(0), m))
    return W, H, pyat, zak, bel, mal, T


def vnutri(p, P):       # строго внутри выпуклого многоугольника
    z = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) for a, b in zip(P, P[1:] + P[:1])]
    return all(k > 0 for k in z) or all(k < 0 for k in z)


def otvety(m, w):
    W, H, pyat, zak, bel, mal, T = figura(m, w)
    return S(pyat[0]), sum(map(S, bel + mal)), 2 * (W + H), S([T[q] for q in 'DRNL'])


zakr = lambda m, w: sum(map(S, figura(m, w)[2] + figura(m, w)[3]))

W, H, pyat, zak, bel, mal, T = figura(5, 10)
det = pyat + zak + bel + mal
assert (len(pyat), len(zak + bel), len(mal)) == (10, 7, 4)
# без дыр и наложений
assert (W, H) == (40, 30) and sum(map(S, det)) == W * H == 1200
for i in range(80):
    for j in range(60):
        p = (F(i, 2) + F(1, 5), F(j, 2) + F(1, 7))
        assert sum(vnutri(p, P) for P in det) == 1
# равные детали равны: все попарные расстояния между вершинами
otpech = lambda P: sorted(dl2(a, b) for a in P for b in P)
for gr in (pyat, zak + bel, mal):
    assert all(otpech(P) == otpech(gr[0]) for P in gr)
for P in zak + bel + mal:       # квадраты: стороны равны, диагонали равны
    assert len({dl2(P[i], P[i - 1]) for i in range(4)}) == 1 and dl2(P[0], P[2]) == dl2(P[1], P[3])
# все вершины — узлы сетки с шагом 5, разрезы вдоль сторон или под 45°; D, E, R, N, L — вершины деталей
uzly = {v for P in det for v in P}
for P in det:
    for a, b in zip(P, P[1:] + P[:1]):
        d = abs(a[0] - b[0]), abs(a[1] - b[1])
        assert a[0] % 5 == a[1] % 5 == 0 and (0 in d or d[0] == d[1])
assert all(T[q] in uzly for q in 'DERNL')
# рисунок условия: закрашены ровно 10 пятиугольников и 4 больших квадрата, все на своих местах (12 единиц SVG = 5 см)
vis = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2ppp-70-1.vis.json')))
ris = vis['г) Чему равна площадь DRNL?']
mnog = [[tuple(map(F, v.split(','))) for v in s.split()] for s in re.findall(r"<polygon points='([^']+)'", ris)]
assert sorted(map(len, mnog)) == [4] * 4 + [5] * 10
v_sm = lambda P: frozenset((x * 5 / 12, H - y * 5 / 12) for x, y in P)
assert {v_sm(P) for P in mnog} == {frozenset(P) for P in pyat + zak} and len(pyat + zak) == 14
# данные и ответы
assert dl2(T['D'], T['E']) == 4 * dl2(T['G'], T['D'])
assert zakr(5, 10) == 950
assert otvety(5, 10) == (75, 250, 140, 650)
# DRNL: нет параллельных сторон, лишние куски по 2,5 · 10,5 · 7,5 · 1,5 клетки
q = [T[c] for c in 'DRNL']
v = [(q[(i + 1) % 4][0] - q[i][0], q[(i + 1) % 4][1] - q[i][1]) for i in range(4)]
assert all(v[i][0] * v[i + 2][1] != v[i][1] * v[i + 2][0] for i in (0, 1))
assert [S([T[c] for c in t]) / 25 for t in ('GDL', 'KRD', 'VNR', 'ZLN')] == [F(5, 2), F(21, 2), F(15, 2), F(3, 2)]
# счёт в левой верхней четверти: 2 пятиугольника и 1 большой квадрат целиком, 2 пятиугольника на оси
chetv = lambda P: all(x <= W / 2 and y >= H / 2 for x, y in P)
assert sum(map(chetv, pyat)) == 2 and sum(map(chetv, zak)) == 1
assert sum(min(x for x, _ in P) < W / 2 < max(x for x, _ in P) or min(y for _, y in P) < H / 2 < max(y for _, y in P) for P in pyat) == 2
# единственность: перебор GD и DE с шагом 1/4 см
st = [F(i, 4) for i in range(1, 161)]
R = [(m, w) for m in st for w in st if w == 2 * m and zakr(m, w) == 950]
assert R == [(5, 10)]
# без «DE = 2 · GD»: при любом w годится m = (950 − 4,5w²) : 10w; без площади годится любой x
bez1 = {otvety((950 - F(9, 2) * w * w) / (10 * w), w) for w in map(F, (8, 10, 12))}
assert all(zakr((950 - F(9, 2) * w * w) / (10 * w), w) == 950 for w in map(F, (8, 10, 12)))
assert len(bez1) == 3 and len({otvety(m, 2 * m) for m in (4, 5, 6)}) == 3
print('ok: x = 5; ответы 75, 250, 140, 650; решение единственно, лишних данных нет')
