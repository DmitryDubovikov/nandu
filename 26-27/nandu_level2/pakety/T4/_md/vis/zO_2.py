from ris import *
# Три коврика 2 × 2 уступами: соседние перекрываются на угловой клетке; клетка (столбец, строка)
D = 16
MATS = [(0, 0), (1, 1), (2, 2)]                       # левая верхняя клетка коврика
CELLS = {(i + a, j + b) for i, j in MATS for a in (0, 1) for b in (0, 1)}
G = {(0, 0): 4, (1, 1): 13, (3, 3): 11}
s = ''
for i, j in sorted(CELLS):
    s += f"<rect x='{i * D}' y='{j * D}' width='{D}' height='{D}' fill='{BG}' stroke='{INK}' stroke-width='0.5'/>"
for i, j in MATS:                                     # край каждого коврика, одним нейтральным цветом
    s += poly([(i * D, j * D), ((i + 2) * D, j * D), ((i + 2) * D, (j + 2) * D), (i * D, (j + 2) * D)], INK, 1.3)
for (i, j), n in G.items():
    s += txt((i + .5) * D, (j + .5) * D + 6.8 * .36, n, LAB, 6.8, '700')
V = {'Сколькими способами Марсела может вышить семь остальных чисел': fig(
    svg(s, label='Три коврика уступами, десять клеток, вышиты числа 4, 13 и 11', mw=250,
        vb=(-5, -5, 4 * D + 10, 4 * D + 10)), 'Верхний, средний и нижний коврики.')}

if __name__ == '__main__':
    import re
    md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-O-2.md')).read()
    pars = [re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', p)) for p in md.split('\n\n')
            if not p.startswith(('|', '```', '#'))]
    for k in V:
        assert sum(p.count(k) for p in pars) == 1, k
    assert len(CELLS) == 10 and set(G) <= CELLS
    save(V, 'T4-O-2')
