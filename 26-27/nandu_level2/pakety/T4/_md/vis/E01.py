from ris import *

PT = {'l1': (0, 0), 'l2': (0, 21), 'l3': (0, 42), 'x': (25, 21), 'r1': (50, 0), 'r2': (50, 21), 'r3': (50, 42)}
ED = [('l1', 'l2'), ('l2', 'l3'), ('r1', 'r2'), ('r2', 'r3'), ('l2', 'x'), ('x', 'r2')]
LB = {'l1': 'l₁', 'l2': 'l₂', 'l3': 'l₃', 'x': 'x', 'r1': 'r₁', 'r2': 'r₂', 'r3': 'r₃'}
MID = {'l2': GOLD, 'r2': GOLD}
assert min(math.dist(PT[p], PT[q]) for p in PT for q in PT if p < q) >= 2 * 7 + 4
V = {}


def grid(l2, l3, r2, rest):
    """Шесть расстановок мира: столбец — банка на перекладине, две строки — порядки в r₁ и r₃."""
    x0, y0, w, h = bbox(PT, 7, 4)
    s = ''
    for i, v in enumerate(rest):
        p, q = [n for n in rest if n != v]
        for j, (t, d) in enumerate([(p, q), (q, p)]):
            g = schema(PT, ED, given={'l1': 1}, nums={'l2': l2, 'l3': l3, 'r2': r2, 'x': v, 'r1': t, 'r3': d}, hi=('x',))
            s += f"<g transform='translate({i * (w + 8):.2f},{j * (h + 5):.2f})'>{g}</g>"
        s += txt(x0 + i * (w + 8) + w / 2, y0 + 2 * h + 10, f'x = {v}', MUT, 5.2, '400')
    return svg(s, vb=(x0, y0, 3 * w + 16, 2 * h + 13), mw=520, label='Шесть расстановок банок')


V['Сколькими способами Росио может расставить шесть остальных банок?'] = fig(
    svg(schema(PT, ED, given={'l1': 1}), PT, 'Стеллаж: две стойки по три места и перекладина', 260), 'Стеллаж.')
V['Номера l₂ и r₂ на средних местах стоек вошли по два раза'] = fig(
    svg(schema(PT, ED, given={'l1': 1}, labels=LB, hi=('l2', 'r2'), fill=MID,
               loops=[(('l1', 'l2', 'l3'), BLUE), (('r1', 'r2', 'r3'), GREEN), (('l2', 'x', 'r2'), VIOLET)]),
        PT, 'Три линии стеллажа, средние места стоек выделены', 300, pad=7),
    'Три линии стеллажа; места l₂ и r₂ входят в две линии каждое.')
V['Для мест x, r₁, r₃ остались банки 2, 3, 4.'] = fig(
    svg(schema(PT, ED, given={'l1': 1}, nums={'l2': 5, 'l3': 6, 'r2': 7}, labels=LB),
        PT, 'Мир l₂ = 5, r₂ = 7', 280, pad=8), 'Мир l₂ = 5, r₂ = 7.')
V['групп три (x = 2, 3, 4), в каждой две строки'] = fig(grid(5, 6, 7, [2, 3, 4]), 'Шесть расстановок при l₂ = 5, r₂ = 7.')
V['Для мест x, r₁, r₃ остались банки 2, 3, 6.'] = fig(
    svg(schema(PT, ED, given={'l1': 1}, nums={'l2': 7, 'l3': 4, 'r2': 5}, labels=LB),
        PT, 'Мир l₂ = 7, r₂ = 5', 280, pad=8), 'Мир l₂ = 7, r₂ = 5.')
V['список устроен так же: x = 2, 3, 6, в каждой группе две строки'] = fig(
    grid(7, 4, 5, [2, 3, 6]), 'Шесть расстановок при l₂ = 7, r₂ = 5.')

md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'glava_01.md')).read()
paras = [' '.join(re_p.replace('*', '').replace('`', '').split()) for re_p in md.split('\n\n')
         if not re_p.startswith(('|', '```', '#', '>', '<small>', '- '))]
for k in V:
    assert sum(k in p for p in paras) == 1 and md.replace('*', '').count(k) == 1, k
save(V, 'T4_glava_01')
