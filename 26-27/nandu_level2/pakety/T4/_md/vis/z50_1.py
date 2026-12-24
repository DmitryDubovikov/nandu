from ris import *
import re
# мост: четыре опоры p1…p4 (кружки), таблички арок l, m, r и итоговая t (квадраты)
R, D, H = 7, 26, 21
PT = {f'p{i + 1}': (i * D, 0) for i in range(4)}
PT.update(l=(D / 2, -H), m=(1.5 * D, -H), r=(2.5 * D, -H), t=(1.5 * D, -2 * H - 5))
SQ = ('l', 'm', 'r', 't')
ED = [('l', 't'), ('m', 't'), ('r', 't')]
ARCH = [('p1', 'l'), ('p2', 'l'), ('p2', 'm'), ('p3', 'm'), ('p3', 'r'), ('p4', 'r')]
VB = (-13, -2 * H - 5 - R - 4, 3 * D + 26, 2 * H + 5 + R + 4 + 22)


def arch(p, q, col=INK, w=0.9):
    """Половина арки: от верха кружка опоры p дугой к боку таблички q."""
    (x1, y1), (x2, y2) = PT[p], PT[q]
    d = 1 if x2 > x1 else -1
    return (f"<path d='M{x1 + 2 * d:.2f},{y1 - R + 0.2:.2f} Q{x1 + 2 * d:.2f},{y2:.2f} {x2 - d * R:.2f},{y2:.2f}' "
            f"fill='none' stroke='{col}' stroke-width='{w}'/>")


def base(col=None, water=True):
    """Арки, столбы опор и вода; col — {(опора, табличка): цвет}."""
    col = col or {}
    s = ''.join(arch(p, q, col.get((p, q), INK), 1.3 if (p, q) in col else 0.9) for p, q in ARCH)
    if water:
        for i in range(4):
            x = i * D
            s += poly([(x - 3, R), (x - 3, 16), (x + 3, 16), (x + 3, R)], DIM, 0.6, close=False)
        x, d = -11, f'M-11,17.5'
        while x < 3 * D + 11 - 1e-9:
            d += f' q2.5,-2 5,0 t5,0'; x += 10
        s += f"<path d='{d}' fill='none' stroke='{BLUE}' stroke-opacity='0.6' stroke-width='0.7'/>"
    return s


def vals(p):
    a, b, e, f = p
    q = (a + b, b + e, e + f)
    return dict(p1=a, p2=b, p3=e, p4=f, l=q[0], m=q[1], r=q[2], t=sum(q))


def sch(under=None, **kw):
    return schema(PT, ED, under=base() if under is None else under, sq=SQ, R=R, **kw)


SETS = [(6, 4, 5, 7), (6, 4, 5, 8), (8, 4, 5, 6), (5, 4, 6, 7)]
V = {}
V['Сколькими способами Лаутаро может заполнить схему моста? Приведи все возможности.'] = fig(
    svg(sch(), label='Мост: четыре пустых кружка на опорах, над ними три пустые таблички арок и одна итоговая', mw=400, vb=VB),
    'Схема моста.')
two = {(p, q): GOLD if p == 'p2' else GREEN for p, q in ARCH if p in ('p2', 'p3')}
V['Вторая и третья опоры стоят под двумя арками каждая'] = fig(
    svg(sch(base(two), labels=dict(p1='p₁', p2='p₂', p3='p₃', p4='p₄', t='S'), fill=dict(p2=GOLD, p3=GREEN)),
        label='От второй опоры дуги идут к левой и средней табличкам, от третьей к средней и правой', mw=400, vb=VB),
    'Каждая средняя опора входит в две таблички.')
PAIR = dict(p1=BLUE, p4=BLUE, p2=GOLD, p3=GOLD, l=VIOLET, r=VIOLET)
arrows = swap(PT, 'p2', 'p3', GOLD, 5, R) + swap(PT, 'p1', 'p4', BLUE, 18, R)
V['Числа 10 и 12 на табличках крайних арок тоже поменялись местами, а 9 и 31 остались'] = fig(
    row([sch(base(water=False), nums=vals((6, 4, 5, 7)), fill=PAIR, over=arrows),
         sch(base(water=False), nums=vals((6, 5, 4, 7)), fill=dict(l=RED, r=RED)),
         sch(base(water=False), nums=vals((7, 5, 4, 6)), fill=PAIR)], PT, ['до обмена', 'обменяли только 4 и 5', 'отразили весь мост'],
        label='Только обмен 4 и 5 даёт две таблички с 11, а отражение всего моста сохраняет все числа', mw=795, vb=VB),
    'В середине две одинаковые таблички. Справа все восемь чисел снова разные.')
def four(sets, cap):
    return row([sch(nums=vals(p)) for p in sets], PT, label=cap, mw=760, vb=VB, gap=2)
LAST = 'опоры 5, 4, 6, 7, арки 9, 10, 13, итог 32 и зеркальное: опоры 7, 6, 4, 5, арки 13, 10, 9, итог 32'   # пункт списка: рисунок встаёт под списком
V[LAST] = fig(
    four(SETS, 'Четыре заполнения: ' + '; '.join(', '.join(map(str, p)) for p in SETS))
    + four([p[::-1] for p in SETS], 'Четыре зеркальных заполнения'),
    'Все 8 заполнений: под каждой схемой стоит зеркальная.')

# проверки: места не налезают, всё внутри рамки, числа верны, ключи — ровно в одном обычном абзаце
N = list(PT.items())
for i, (a, p) in enumerate(N):
    assert VB[0] <= p[0] - R and p[0] + R <= VB[0] + VB[2] and VB[1] <= p[1] - R and p[1] + R <= VB[1] + VB[3]
    for b, q in N[:i]:
        assert math.dist(p, q) >= 2 * R + 4, (a, b)
        if a in SQ and b in SQ:
            assert max(abs(p[0] - q[0]), abs(p[1] - q[1])) >= 2 * R + 4, (a, b)
        elif a in SQ or b in SQ:              # угол квадрата — кружок
            dx, dy = max(abs(p[0] - q[0]) - R, 0), max(abs(p[1] - q[1]) - R, 0)
            assert math.hypot(dx, dy) >= R + 2, (a, b)
low = max(float(y) for y in re.findall(r'[-\d.]+,([-\d.]+)', arrows))
assert low / 2 + R / 2 < VB[1] + VB[3] and low < 2 * (VB[1] + VB[3])     # низ дуги (середина кривой) внутри рамки
print('низ управляющей точки дуги', low, 'низ рамки', VB[1] + VB[3])
for p in SETS:
    for q in (p, p[::-1]):
        v = vals(q).values()
        assert len(set(v)) == 8 and min(v) >= 4 and max(v) <= 32
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4-50.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
lists = [norm(p) for p in src.split('\n\n') if p[:2] == '- ']
for k in V:
    where = lists if k == LAST else par
    assert norm(k) == k and sum(p.count(k) for p in where) == 1 and norm(src).count(k) == 1, k
save(V, 'T4-50-1')
