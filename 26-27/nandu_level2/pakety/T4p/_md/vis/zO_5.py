"""Рисунок условия T4p-O-5: удары робота-барабанщика в первых пяти тактах, один кружок — один удар."""
from ris import *

HITS = [3, 1, 4, 2, 2]
w, h = 26, 16
s = ''
for i, m in enumerate(HITS):
    s += rect(i * w, 0, w, h, None, stroke=DIM, sw=0.5)
    s += txt(i * w + w / 2, -2.5, f'такт {i + 1}', MUT, 4.2, '400')
    for j in range(m):
        s += f"<circle cx='{i * w + w / 2 + (j - (m - 1) / 2) * 5.4:.2f}' cy='{h / 2}' r='2' fill='{GOLD}'/>"

V = {'Сколько всего раз робот ударил в барабан?': fig(
    svg(s, len(HITS) * w, h, 'Удары в тактах 1–5', mw=520, x=-2, y=-8, pad=2),
    'Такты 1–5: один кружок — один удар.')}
save(V, 'T4p-O-5', '_md/T4p-O.md')
