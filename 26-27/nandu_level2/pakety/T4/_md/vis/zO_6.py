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

# проверки: места не налезают, всё внутри рамки, ключ стоит ровно в одном обычном абзаце
P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
print('между центрами', round(dmin, 2), '| рамка', [round(v, 1) for v in vb])
assert dmin >= 2 * RR + 4
for x, y in P:
    assert vb[0] < x - RR and x + RR < vb[0] + vb[2] and vb[1] < y - RR and y + RR < yb
assert yb + 4 < vb[1] + vb[3]
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-O-6.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
save(V, 'T4-O-6')
