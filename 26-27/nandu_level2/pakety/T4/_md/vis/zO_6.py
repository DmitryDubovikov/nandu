from ris import *
import re
# горка: ряды из 1, 2 и 3 апельсинов; соседние центры — равносторонний треугольник со стороной D
RR, D = 9, 22.5
H = D * math.sqrt(3) / 2
PT = {f'{r}{i}': ((i - r / 2) * D, r * H) for r in range(3) for i in range(r + 1)}
yb = 2 * H + RR + 0.6                                # столешница сразу под нижним рядом
xl, xr = -D - RR - 9, D + RR + 9
TABLE = poly([(xl, yb), (xr, yb), (xr, yb + 4), (xl, yb + 4)], MUT, 0.7, 0.15)
vb = (xl - 4, -RR - 5, xr - xl + 8, yb + 4 + RR + 5 + 4)

V = {}
V['Какое число написано на каждом из шести апельсинов? Покажи.'] = fig(
    svg(schema(PT, R=RR, under=TABLE), PT,
        'Горка на прилавке: вверху один апельсин, под ним два, внизу три; цены не вписаны', 300, vb=vb),
    'Горка апельсинов на прилавке.')

# Два пути к одной цене. Раздвинем ряды, чтобы поместились множители на стрелках.
grid = {key: (x * 1.7, y * 1.7) for key, (x, y) in PT.items()}
routes = [('00', '10', 3, GOLD), ('10', '21', 2, GOLD), ('00', '11', 2, BLUE), ('11', '21', 3, BLUE)]
def step(a, b, k, color):
    x, y = grid[a]
    X, Y = grid[b]
    dist = math.dist(grid[a], grid[b])
    dx, dy = (X - x) / dist, (Y - y) / dist
    side = -1 if color == GOLD else 1
    tip = X - dx * RR, Y - dy * RR
    back = X - dx * (RR + 4), Y - dy * (RR + 4)
    points = [tip] + [(back[0] + s * dy, back[1] - s * dx) for s in (-1.6, 1.6)]
    return (poly(points, color, 0.3, 1) +
            txt((x + X) / 2 + 8 * side, (y + Y) / 2 + 1.8, f'· {k}', color, 4.8))
V['В середину нижнего ряда ведут два пути.'] = fig(
    svg(schema(grid, ED=[(a, b) for a, b, _, _ in routes], hedges=[(a, b, c) for a, b, _, c in routes],
               nums=dict(zip(grid, ('x', '3x', '2x', '9x', '6x', '4x'))), hi=('21',), R=RR,
               over=''.join(step(*r) for r in routes)), grid, 'Путь через 3x и путь через 2x дают 6x', 325, R=RR),
    'Один апельсин, два способа найти цену.')

# проверки: места не налезают, всё внутри рамки, ключ стоит ровно в одном обычном абзаце
P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
print('между центрами', round(dmin, 2), '| рамка', [round(v, 1) for v in vb])
assert dmin >= 2 * RR + 4
for x, y in P:
    assert vb[0] < x - RR and x + RR < vb[0] + vb[2] and vb[1] < y - RR and y + RR < yb
assert yb + 4 < vb[1] + vb[3]
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4-O.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
save(V, 'T4-O-6')
