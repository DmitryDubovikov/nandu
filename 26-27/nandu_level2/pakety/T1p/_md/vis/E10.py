from ris import *
V = {}

# три одинаковых рулона: закрашена израсходованная доля, справа — метры сверх доли
def rulony():
    s, L, b, y = '', 20, 9, 14
    s += f"<path d='M{L + .4} 9.6V8H{L + 8 * b - .4}V9.6' fill='none' stroke='{INK}' stroke-width='0.6'/>" + txt(L + 4 * b, 5.5, 'N(рулон) = 8x', INK)
    for name, k, frac, m, col in [('Антон', 4, '1/2 = 4/8', 22, BLUE), ('Борис', 5, '5/8', 3, GREEN), ('Виктор', 3, '3/8', 45, VIOLET)]:
        s += txt(L - 3, y + 6.3, name, INK, anchor='end')
        for i in range(8):
            on = i < k
            s += f"<rect x='{L + i * b}' y='{y}' width='{b}' height='10' fill='{col if on else 'none'}' fill-opacity='0.25' stroke='{INK if on else DIM}' stroke-width='0.4'/>"
            if on: s += txt(L + (i + .5) * b, y + 6.2, 'x', LAB, 4)
        s += f"<rect x='{L}' y='{y}' width='{k * b}' height='10' fill='none' stroke='{col}' stroke-width='0.9'/>"
        s += txt(L + k * b / 2, y + 14.6, frac, col)
        s += txt(L + 8 * b + 3, y + 6.3, f'и ещё {m} м', col, anchor='start')
        y += 21
    return svg(s, 'Три одинаковых рулона по восемь частей x', L + 8 * b + 26, y - 3)
V['N(израсходовал Виктор) = 3x + 45'] = fig(rulony(), 'Три рулона: закрашена израсходованная доля, ещё 22, 3 и 45 м израсходованы из того же рулона.')

def pryamaya():
    X = lambda v: 14 + (v - 18) * 20
    s = f"<path d='M5 14H103' stroke='{DIM}' stroke-width='0.7'/>"
    s += f"<path d='M{X(19)} 14H{X(21)}' stroke='{GOLD}' stroke-width='1.4'/>"
    for v in range(18, 23):
        s += f"<path d='M{X(v)} 12.6V15.4' stroke='{MUT}' stroke-width='0.6'/>" + txt(X(v), 22, str(v), GOLD if v == 20 else LAB if v in (19, 21) else MUT, 4)
    for v in (19, 21): s += f"<circle cx='{X(v)}' cy='14' r='1.7' fill='{BG}' stroke='{INK}' stroke-width='0.8'/>"
    s += f"<circle cx='{X(20)}' cy='14' r='1.9' fill='{GOLD}'/>"
    s += txt(X(19), 7, 'x &gt; 19', INK) + txt(X(21), 7, 'x &lt; 21', INK)
    return svg(s, 'Числа между 19 и 21', 108, 25)
V['x — целое число больше 19 и меньше 21'] = fig(pryamaya(), 'Пустые кружки напоминают, что равенство не подходит.')
save(V, 'T1p_glava_10')
