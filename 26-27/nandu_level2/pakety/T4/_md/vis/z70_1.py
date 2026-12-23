from ris import *
import re
# треугольный стенд: углы x (верх), p (левый нижний), q (правый нижний), по два гвоздика внутри сторон
D, R = 24, 7
H = D * math.sqrt(3) / 2
PT = {'x': (1.5 * D, 0),
      'l2': (D, H), 'r': (2 * D, H),
      'l1': (D / 2, 2 * H), 'g': (2.5 * D, 2 * H),
      'p': (0, 3 * H), 'b1': (D, 3 * H), 'b2': (2 * D, 3 * H), 'q': (3 * D, 3 * H)}
SIDES = {'left': ('p', 'l1', 'l2', 'x'), 'right': ('x', 'r', 'g', 'q'), 'down': ('p', 'b1', 'b2', 'q')}
COL = {'left': BLUE, 'right': VIOLET, 'down': GREEN}
ED = [(s[i], s[i + 1]) for s in SIDES.values() for i in range(3)]
G = {'p': 2, 'q': 3, 'g': 4}
LET = {'x': 'x', 'l1': 'l₁', 'l2': 'l₂', 'r': 'r', 'b1': 'b₁', 'b2': 'b₂'}
FILL = {'l1': BLUE, 'l2': BLUE, 'r': VIOLET, 'b1': GREEN, 'b2': GREEN}
VB = bbox(PT, R, 6)


def one(label, cap, mw=300, **kw):
    return fig(svg(schema(PT, ED, given=G, R=R, **kw), label=label, mw=mw, vb=VB), cap)


def nums(x, l1, l2, r, b1, b2):
    return {'x': x, 'l1': l1, 'l2': l2, 'r': r, 'b1': b1, 'b2': b2}


A = [nums(1, l, 14 - l, 9, b, 12 - b) for b in (5, 7) for l in (6, 8)]
B = [nums(7, l, 10 - l, 5, b, 14 - b) for b in (6, 8) for l in (1, 9)]


def line(ws, label):
    return row([schema(PT, ED, given=G, nums=w, R=R, fill=FILL) for w in ws], PT, label=label, mw=760, vb=VB)


V = {}
V['Сколькими способами Эмилия может заполнить шесть оставшихся гвоздиков? Приведи все возможности.'] = one(
    'Треугольный стенд: девять гвоздиков, номера 2, 3 и 4 уже висят', 'Стенд.')
V['Номер на верхнем углу обозначим x, номера на пустых гвоздиках сторон обозначим'] = one(
    'Три стороны стенда обведены, верхний угол x выделен', 'Три стороны стенда.',
    labels=LET, hi=('x',), loops=[(SIDES[k], COL[k]) for k in SIDES])
V['Номера l₁ и l₂ на левой стороне тоже можно поменять местами'] = one(
    'x = 1: обмен номеров на двух гвоздиках нижней стороны и на двух гвоздиках левой', 'Обмен внутри стороны.',
    nums={'x': 1}, labels={k: v for k, v in LET.items() if k != 'x'}, fill=FILL,
    over=swap(PT, 'b1', 'b2', GREEN, 6, R) + swap(PT, 'l2', 'l1', BLUE, 6, R))
V['S_{слева} = 2 + 6 + 8 + 1 = 17 ✓'] = one('x = 1: справа 9, снизу 5 и 7, слева 6 и 8', 'x = 1, S = 17.',
    nums=A[0], fill=FILL)
V['S_{слева} = 2 + 1 + 9 + 7 = 19 ✓'] = one('x = 7: справа 5, снизу 6 и 8, слева 1 и 9', 'x = 7, S = 19.',
    nums=B[0], fill=FILL)
V['Все возможности по порядку: сначала четыре при x = 1, потом четыре при x = 7.'] = fig(
    line(A, 'Четыре способа при x = 1') + line(B, 'Четыре способа при x = 7'), 'Восемь способов.')

# проверки: места не налезают; суммы на каждом рисунке; ключ — ровно в одном обычном абзаце
P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
assert dmin >= 2 * R + 4 - 1e-9, dmin
for w in A + B:
    z = {**w, **G}
    assert sorted(z.values()) == list(range(1, 10)) and len({sum(z[n] for n in s) for s in SIDES.values()}) == 1
assert len({tuple(w.items()) for w in A + B}) == 8
for a, b in (('b1', 'b2'), ('l2', 'l1')):       # дуги обмена внутри рамки рисунка
    q = [float(t) for t in re.findall(r'-?\d+\.\d+', re.search(r"d='([^']+)'", swap(PT, a, b, GREEN, 6, R)).group(1))]
    for X, Y in zip(q[::2], q[1::2]):
        assert VB[0] < X < VB[0] + VB[2] and VB[1] < Y < VB[1] + VB[3], (a, b, X, Y)
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-70-1.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
print('мин. расстояние', round(dmin, 2))
save(V, 'T4-70-1')
