from ris import *
V = {}
B, OST = 5.25, 3  # ширина кирпичика 1/20, кирпичиков в остатке
PARTS = [('тюльпаны без 4', 5, '1/4', BLUE), ('нарциссы без 5', 8, '2/5', GREEN), ('ирисы без 3', 4, '1/5', VIOLET)]

def rect(x, y, w, h, col, op, st, sw=0.4):
    return f"<rect x='{x:.2f}' y='{y}' width='{w:.2f}' height='{h}' fill='{col}' fill-opacity='{op}' stroke='{st}' stroke-width='{sw}'/>"

def klumba(zoom):
    s, x, y = '', 5, 8
    for word, k, frac, col in PARTS:
        s += ''.join(rect(x + i * B, y, B, 10, col, 0.10, DIM) for i in range(k))
        s += rect(x, y, k * B, 10, 'none', 0, col, 0.9)
        s += txt(x + k * B / 2, y - 2.5, word, col) + ('' if zoom else txt(x + k * B / 2, y + 14.6, frac, col))
        x += k * B
    s += ''.join(rect(x + i * B, y, B, 10, GOLD, 0.28, DIM) for i in range(OST)) + rect(x, y, OST * B, 10, 'none', 0, GOLD, 0.9)
    if not zoom:
        s += txt(x + OST * B + 3, y + 4.2, 'остаток', GOLD, anchor='start') + txt(x + OST * B + 3, y + 9.2, '3/20 = 1 − 17/20', GOLD, anchor='start')
        return svg(s, 'Все цветы клумбы: 20 равных частей, доли заняли 17', 148, 25)
    s += txt(x + OST * B + 3, y + 6.3, '3/20', GOLD, anchor='start')
    y2, L, u = 40, 26, 7   # увеличенный остаток: 12 цветков
    s += f"<path d='M{x} 18L{L} {y2}M{x + OST * B} 18L{L + 12 * u} {y2}' stroke='{GOLD}' stroke-width='0.5' stroke-dasharray='1.6 1.2' fill='none'/>"
    xx = L
    for (word, *_, col), n in zip(PARTS, (4, 5, 3)):
        s += ''.join(rect(xx + i * u, y2, u, 10, col, 0.22, DIM) for i in range(n))
        s += rect(xx, y2, n * u, 10, 'none', 0, col, 0.9) + num(xx + n * u / 2, y2 + 6.4, n)
        s += txt(xx + n * u / 2, y2 + 14.6, word.split()[0], col)
        xx += n * u
    return svg(s, 'Остаток клумбы крупно: 4, 5 и 3 цветка', 126, 58)

def vidy():
    s, y, left, b = '', 3, 26, 9
    for (word, k, frac, col), n in zip(PARTS, (4, 5, 3)):
        s += txt(left - 3, y + 6.3, word.split()[0], col, anchor='end')
        s += ''.join(rect(left + i * b, y, b, 10, col, 0.10, DIM) for i in range(k))
        s += rect(left, y, k * b, 10, 'none', 0, col, 0.9) + num(left + k * b / 2, y + 6.4, f'80 · {frac}')
        w = n * b / 4
        s += rect(left + k * b, y, w, 10, GOLD, 0.28, GOLD, 0.9) + txt(left + k * b + w + 2, y + 6.3, f'+ {n}', GOLD, 4, '700', 'start')
        y += 15
    return svg(s, 'Каждый вид цветов: доля от 80 и ещё число', 122, y - 1)

V['Остаток целого = 1 − 17/20 = 3/20'] = fig(klumba(False), 'Все цветы клумбы: двадцать равных частей.')
V['3/20 всех цветов составляют 4 тюльпана, 5 нарциссов и 3 ириса вместе'] = fig(klumba(True), 'Внизу один кирпичик — один цветок. Наверху один кирпичик — 1/20 всех цветов.')
V['Четверть всех цветов — это 20 цветов'] = fig(vidy(), 'Цветы каждого вида: доля от 80 и ещё число.')
save(V, 'T1p_glava_09')
