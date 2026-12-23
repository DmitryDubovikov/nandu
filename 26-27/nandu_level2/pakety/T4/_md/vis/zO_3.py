from ris import *
import re
# раковина: спираль r = B·t, кружки на средней линии завитка, стенка раковины на полвитка в стороне
B, RR, STEP = 3.7, 7, 23
def at(t, b=0.0):
    r = B * (t + b)
    return (r * math.cos(t), r * math.sin(t))
ts = [0.6]
while len(ts) < 5:                                   # следующий кружок на расстоянии STEP от предыдущего
    t = ts[-1] + 0.3
    while math.dist(at(t), at(ts[-1])) < STEP:
        t += 0.002
    ts.append(t)
PT = {f'd{i + 1}': at(t) for i, t in enumerate(ts)}
def curve(t0, t1, b=0.0, n=160):
    return [at(t0 + (t1 - t0) * i / n, b) for i in range(n + 1)]
END = ts[-1] + 0.62
s0 = math.pi                                         # стенка начинается там, где уже не задевает d₁
while math.dist(at(s0, -math.pi), PT['d1']) < RR + 2.5:
    s0 += 0.01
wall = curve(s0, END + 2 * math.pi, -math.pi)        # наружный край витка t — это внутренний край витка t + 2π
mouth = [at(END, -math.pi), at(END, math.pi)]
SHELL = poly(wall, MUT, 0.8, close=False) + poly(mouth, MUT, 0.8, close=False) + poly(curve(ts[0], ts[-1]), INK, 0.6, close=False)
LAB5 = {f'd{i}': 'd' + '₁₂₃₄₅'[i - 1] for i in range(1, 6)}
xs, ys = zip(*(wall + mouth))
vb = (min(xs) - 4, min(ys) - 4, max(xs) - min(xs) + 8, max(ys) - min(ys) + 8)

V = {}
V['Как Вера может заполнить кружки раковины? Приведи все возможности.'] = fig(
    svg(schema(PT, labels=LAB5, R=RR, under=SHELL), PT,
        'Раковина улитки: пять пустых кружков d₁, d₂, d₃, d₄, d₅ идут по завитку от середины к краю', 330, vb=vb),
    'Раковина улитки.')

# проверки: кружки не налезают друг на друга, стенка не задевает кружков, ключ стоит ровно в одном обычном абзаце
P = list(PT.values())
dmin = min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i])
wmin = min(math.dist(p, q) for p in P for q in wall + mouth)
print('между центрами', round(dmin, 2), '| от центра до стенки', round(wmin, 2), '| рамка', [round(v, 1) for v in vb])
assert dmin >= 2 * RR + 4 and wmin >= RR + 1.5
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-O-3.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
save(V, 'T4-O-3')
