from ris import *
V = {}
V['после хлеба осталось 1 − 2/7 = 5/7'] = fig(bars([dict(parts=[
    ('хлеб', 2, '2/7', None, GOLD), ('осталось после хлеба', 5, '5/7 = 1 − 2/7', None, BLUE)])]),
    'Вся мука: семь равных частей.')

# булочки — 4 из 5 кирпичиков остатка; остаток отмечен скобкой снизу
b, x0 = 90 / 7, 5
s = ''
for word, i, k, frac, col in [('хлеб', 0, 2, '2/7', GOLD), ('булочки', 2, 4, '4/7', GREEN), ('', 6, 1, '', DIM)]:
    x = x0 + i * b
    for j in range(k):
        s += f"<rect x='{x + j * b:.2f}' y='8' width='{b:.2f}' height='10' fill='{col}' fill-opacity='0.12' stroke='{DIM}' stroke-width='0.4'/>"
    s += f"<rect x='{x:.2f}' y='8' width='{k * b:.2f}' height='10' fill='none' stroke='{col}' stroke-width='0.9'/>"
    if word: s += txt(x + k * b / 2, 5.5, word, col) + txt(x + k * b / 2, 22.6, frac, col)
l, r = x0 + 2 * b + .4, x0 + 7 * b - .4
s += f"<path d='M{l:.2f} 25.4V27H{r:.2f}V25.4' fill='none' stroke='{BLUE}' stroke-width='0.6'/>" + txt((l + r) / 2, 31.4, '5/7: осталось после хлеба', BLUE)
V['N(всей муки) · 5/7 · 4/5'] = fig(svg(s, 'Булочки — доля остатка', 100, 34), 'Те же четыре кирпичика — это 4/5 остатка и 4/7 всего запаса.')

V['30 кг составляют 6/7 всей муки'] = fig(bars([dict(parts=[
    ('хлеб и булочки', 6, '6/7', '30 кг', GOLD), ('', 1, '', None, DIM)], total='вся мука: ?')]),
    'На хлеб и булочки ушло шесть кирпичиков из семи.')
V['Пекарь привёз 35 кг, на булочки ушло 4/7'] = fig(bars([dict(parts=[
    ('хлеб', 2, '2/7', None, GOLD), ('булочки', 4, '4/7', '?', GREEN), ('', 1, '', None, DIM)], total='вся мука: 35 кг')]),
    'Булочки как доля всей муки.')
save(V, 'T1p_glava_06')
