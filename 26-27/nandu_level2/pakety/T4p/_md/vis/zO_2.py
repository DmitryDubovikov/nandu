"""Условие T4p-O-2: первые 12 фонарей набережной. Стекло и плафон ставит программа по двум кругам условия."""
from ris import *

STEKLO = 'ЖБЗБ'
PLAFON = ['шар', 'куб', 'шар', 'шар', 'конус', 'куб', 'шар', 'конус', 'куб', 'конус']
COL = {'Ж': GOLD, 'Б': '#ffffff', 'З': GREEN}
N, W = 12, 14
s = f"<path d='M0 27H{N * W}' fill='none' stroke='{DIM}' stroke-width='0.7'/>"
for i in range(N):
    q, f = STEKLO[i % len(STEKLO)], PLAFON[i % len(PLAFON)]
    m = i * W + W / 2
    st = f"fill='{COL[q]}' fill-opacity='0.8' stroke='{COL[q]}' stroke-width='0.5'"
    s += f"<path d='M{m} 10V27' fill='none' stroke='{MUT}' stroke-width='0.9'/>"
    if f == 'шар':
        s += f"<circle cx='{m}' cy='5' r='5' {st}/>"
    elif f == 'куб':
        s += f"<rect x='{m - 4.6}' y='0.8' width='9.2' height='9.2' {st}/>"
    else:
        s += f"<path d='M{m} 0L{m + 5.4} 10H{m - 5.4}z' {st}/>"
    s += txt(m, 6.6 if f != 'конус' else 8.4, q, BG, 4.2, '700') + txt(m, 32, i + 1, MUT, 3.6, '400')
s += txt(N * W + 4, 27, '…', MUT, 4.6)
V = {'Сколько среди первых 300 фонарей таких': fig(
    svg(s, N * W + 4, 32, 'Первые 12 фонарей набережной', mw=620, y=-3),
    'Стекло: Ж — жёлтое, Б — белое, З — зелёное. Плафон: круг — шар, квадрат — куб, треугольник — конус.')}
save(V, 'T4p-O-2', '_md/T4p-O.md')
