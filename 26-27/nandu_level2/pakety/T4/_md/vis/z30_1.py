from ris import *
import re
# паутина: центр m, на трёх длинных нитях ближние узлы t, l, r и крайние T, L, R
D, RR = 30, 8
def pt(n, deg):
    return (n * D * math.cos(math.radians(deg)), -n * D * math.sin(math.radians(deg)))
PT = {'m': (0, 0), 't': pt(1, 90), 'T': pt(2, 90), 'l': pt(1, 210), 'L': pt(2, 210), 'r': pt(1, 330), 'R': pt(2, 330)}
ED = [('m', 't'), ('t', 'T'), ('m', 'l'), ('l', 'L'), ('m', 'r'), ('r', 'R')]
WEB = poly([PT[k] for k in 'tlr'], DIM, 0.5) + poly([PT[k] for k in 'TLR'], DIM, 0.5)   # поперечные нити, тускло
GROW = [('T', 't', 2), ('t', 'm', 2), ('m', 'l', 2), ('l', 'L', 2), ('m', 'r', 3), ('r', 'R', 3)]


def arrow(p, q, k):
    """Стрелка роста от p к q: наконечник у границы q, множитель сбоку от середины отрезка."""
    (x1, y1), (x2, y2) = PT[p], PT[q]
    ux, uy = (x2 - x1) / D, (y2 - y1) / D
    ex, ey = x2 - ux * RR, y2 - uy * RR
    bx, by = ex - ux * 3.4, ey - uy * 3.4
    s = f"<polygon points='{ex:.2f},{ey:.2f} {bx - uy * 1.7:.2f},{by + ux * 1.7:.2f} {bx + uy * 1.7:.2f},{by - ux * 1.7:.2f}' fill='{BLUE}'/>"
    nx, ny = (-uy, ux) if ux < -0.01 else (uy, -ux)      # внешняя сторона: справа у верхней нити, сверху у левой и правой
    mx, my = (x1 + x2) / 2 + nx * 5, (y1 + y2) / 2 + ny * 5
    return s + txt(mx, my + 1.6, f'·{k}', BLUE, 4.4, '700')


def draw(label, mw=330, **kw):
    return svg(schema(PT, ED, R=RR, under=WEB, **kw), PT, label, mw, R=RR)


V = {}
V['Сколько капель в каждом узле паутины? Покажи.'] = fig(
    draw('Паутина: центр и три длинные нити, на каждой по два узла, все узлы пустые'), 'Семь узлов паутины.')
V['Каждое число капель равно x, умноженному на целое число ⇒ дробей нет.'] = fig(
    draw('Числа капель через x: на верхней нити x и 2x, в центре 4x, на левой нити 8x и 16x, на правой 12x и 36x',
         nums={'T': 'x', 't': '2x', 'm': '4x', 'l': '8x', 'L': '16x', 'r': '12x', 'R': '36x'},
         hi=('T',), hedges=[(p, q, BLUE) for p, q, _ in GROW],
         over=''.join(arrow(*g) for g in GROW)),
    'Числа капель через x, стрелки идут от меньшего числа к большему.')
V['Другого заполнения нет: сумма 474 задаёт x однозначно.'] = fig(
    draw('Ответ: на верхней нити 6 и 12, в центре 24, на левой нити 48 и 96, на правой 72 и 216',
         nums={'T': 6, 't': 12, 'm': 24, 'l': 48, 'L': 96, 'r': 72, 'R': 216}), 'Капли в узлах паутины.')

# проверки: места не налезают; поперечные нити не задевают чужих мест; каждый ключ — ровно в одном обычном абзаце
P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
assert dmin >= 2 * RR + 4 - 1e-9, dmin
assert D * math.cos(math.radians(60)) >= RR + 4          # ближняя поперечная нить — центр
def seg(c, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((c[0] - a[0]) * vx + (c[1] - a[1]) * vy) / (vx * vx + vy * vy)))
    return math.dist(c, (a[0] + t * vx, a[1] + t * vy))
for tri in ('tlr', 'TLR'):
    for i in range(3):
        p, q = tri[i], tri[(i + 1) % 3]
        for k in PT:
            if k not in (p, q):
                assert seg(PT[k], PT[p], PT[q]) >= RR + 4, (k, p, q)
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-30-1.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
print('мин. расстояние', round(dmin, 2))
save(V, 'T4-30-1')
