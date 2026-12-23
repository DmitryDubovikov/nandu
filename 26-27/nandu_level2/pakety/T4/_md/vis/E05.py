from ris import *
import re
# лоток 2 × 3: верхняя строка t1, t2, t3, нижняя b1, b2, b3
G = 22
PT = {f'{r}{i}': ((i - 1) * G, j * G) for j, r in enumerate('tb') for i in (1, 2, 3)}
SQ = tuple(PT)
SUB = {'1': '₁', '2': '₂', '3': '₃'}
LET = {p: p[0] + SUB[p[1]] for p in PT}
TRAY = f"<rect x='-11.5' y='-11.5' width='{2 * G + 23}' height='{G + 23}' rx='3' fill='none' stroke='{DIM}' stroke-width='0.9'/>"
VB = (-14, -14, 2 * G + 28, G + 28)


def girka(x, y, n):
    """гирька: трапеция с ручкой и числом"""
    return (ring(x, y - 6.2, 1.5, INK, 0.6)
            + poly([(x - 3.6, y - 4.6), (x + 3.6, y - 4.6), (x + 5, y + 4.6), (x - 5, y + 4.6)], INK, 0.6)
            + txt(x, y + 1.9, n, LAB, 5.2, '700'))


def mir(t1, b1, b2):
    return schema(PT, sq=SQ, nums={'t1': t1, 'b1': b1, 'b2': b2}, labels={p: LET[p] for p in ('t2', 't3', 'b3')},
                  fill={'t1': BLUE, 'b1': BLUE}, hi=('b2',), under=TRAY)


V = {}
gir = ''.join(girka(-13 + 14 * i, 50, n) for i, n in enumerate((3, 4, 6, 9, 12, 15)))
V['Сколькими способами Рамон может разложить гирьки? Объясни, как ты их считал.'] = fig(
    svg(schema(PT, sq=SQ, under=TRAY) + gir, label='Пустой лоток 2 × 3 и шесть гирек', mw=270, vb=(-21, -14, 86, 72)),
    'Лоток и шесть гирек.')
V['гирька в t₁ решает, какая гирька лежит в b₁.'] = fig(
    svg(schema(PT, sq=SQ, labels=LET, hi=('t1', 'b1'), fill={'t1': BLUE, 'b1': BLUE}, loops=[(('t1', 'b1'), BLUE)], under=TRAY),
        label='Буквы ячеек, левый столбец выделен', mw=240, vb=VB),
    'Буквы ячеек; в левом столбце t₁ · b₁ = 36.')
for key, w, b2s in (
        ('в b₂ годится только 15, и гирьки 4, 6, 9 встают в t₂, t₃, b₃ в любом порядке', (3, 12), (15,)),
        ('в b₂ годятся 12 и 15 ⇒ две группы, в каждой шесть строк.', (4, 9), (12, 15)),
        ('в b₂ годятся 6, 12 и 15 ⇒ три группы, в каждой шесть строк.', (9, 4), (6, 12, 15)),
        ('в b₂ годится любая из гирек 4, 6, 9, 15 ⇒ четыре группы, в каждой шесть строк.', (12, 3), (4, 6, 9, 15))):
    assert w[0] * w[1] == 36 and all(b > w[1] for b in b2s)
    V[key] = fig(row([mir(*w, b) for b in b2s], PT, [f'b₂ = {b}' for b in b2s], f'Мир N{w}: группы по b₂',
                     170 * len(b2s), vb=VB), f'Мир N{w}: группы по b₂.')

# проверки: места не налезают, каждый ключ — ровно в одном обычном абзаце главы
P = list(PT.values())
assert min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i]) >= 2 * 7 + 4
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'glava_05.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
save(V, 'T4_glava_05')
