from ris import *

def parom(vals, coffee, tea, cap):
    names = [('только кофе', 28, BLUE), ('оба', 16, GOLD), ('только чай', 38, GREEN), ('ни одного', 22, MUT)]
    zones = [(n, v, w, col) for (n, w, col), v in zip(names, vals)]
    return fig(gruppy(zones, top=[(0, 1, coffee, BLUE)],
                      bottom=[(1, 2, tea, GREEN), (0, 3, 'всего 60', INK, 1)], label=cap), cap + '.')

V = {}
V['четыре группы вместе составляют 60 пассажиров парома'] = parom(
    ['x − 7', '7', '3x − 7', '3'], 'кофе: x', 'чай: 3x', 'Пассажиры парома: четыре группы, записанные через x')
V['N(чай) = 3x = 3 · 16 = 48'] = parom(
    ['16 − 7 = 9', '7', '48 − 7 = 41', '3'], 'кофе: 16', 'чай: 48', 'Скобки «кофе» и «чай» захватывают одних и тех же семерых пассажиров')
save(V, 'T1pppp_glava_06')
