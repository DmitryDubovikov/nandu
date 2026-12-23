from ris import *
# Плот из двух щитов 2 × 2 с общей угловой клеткой; клетка (столбец, строка); под плотом восемь ящиков
D = 16
MATS = [(0, 0), (1, 1)]                               # левая верхняя клетка щита
CELLS = {(i + a, j + b) for i, j in MATS for a in (0, 1) for b in (0, 1)}
W = (1, 2, 3, 4, 8, 9, 12, 13)
s = ''
for i, j in sorted(CELLS):
    s += f"<rect x='{i * D}' y='{j * D}' width='{D}' height='{D}' fill='{BG}' stroke='{INK}' stroke-width='0.5'/>"
for i, j in MATS:                                     # край каждого щита, одним нейтральным цветом
    s += poly([(i * D, j * D), ((i + 2) * D, j * D), ((i + 2) * D, (j + 2) * D), (i * D, (j + 2) * D)], INK, 1.3)
B, STEP = 10, 12.5                                    # ящик и шаг ряда ящиков
X0 = 1.5 * D - (7 * STEP + B) / 2
for n, w in enumerate(W):
    x, y = X0 + n * STEP, 3 * D + 9
    s += f"<rect x='{x:.2f}' y='{y}' width='{B}' height='{B}' rx='0.8' fill='none' stroke='{INK}' stroke-width='0.6'/>"
    s += txt(x + B / 2, y + B / 2 + 5 * .36, w, LAB, 5, '700')
V = {'Сколькими способами Тадео может поставить на плот семь ящиков': fig(
    svg(s, label='Плот из двух щитов 2 × 2 с общей угловой клеткой и восемь ящиков', mw=340,
        vb=(X0 - 4, -4, 7 * STEP + B + 8, 3 * D + 9 + B + 8)), 'Плот из семи клеток и восемь ящиков, вес в кг.')}

if __name__ == '__main__':
    import re
    md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-O-4.md')).read()
    pars = [re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', p)) for p in md.split('\n\n')
            if not p.startswith(('|', '```', '#'))]
    for k in V:
        assert sum(p.count(k) for p in pars) == 1, k
    assert len(CELLS) == 7 and STEP > B
    save(V, 'T4-O-4')
