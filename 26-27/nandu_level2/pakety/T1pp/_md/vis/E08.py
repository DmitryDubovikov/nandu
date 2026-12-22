"""Рисунки главы 8 учебника Т1″ (склад спортивного магазина: велосипеды, самокаты, ролики). Запуск: python3 E08.py"""
from ris import *
V = {}
COLS = [('велосипеды', BLUE), ('самокаты', GREEN), ('пары роликов', VIOLET)]
ROWS = [('момент 1', 'самокаты = 3 · велосипеды,', ['b', '3b', '3b + 12']),
        ('момент 2', 'всего 138', ['b + 35', '3b − 14', '3b + 12'])]
LEFT, CW, CH, GAP, ROW0 = 66, 40, 12, 30, 10   # CW, CH, GAP, ROW0 — как в ris.moments

def mom(step=None, eq=False):
    """moments + вторая строка у имени момента 1 и у действия (в ris.moments место только для одной)."""
    s = moments(COLS, ROWS, [(None, 0, '+ 35', 'привезли 35 велосипедов,')], step=step, eq=eq,
                eqs={2: ('all', None, 'всего 138')}, left=LEFT)
    c1 = GOLD if step == 1 else INK
    hot = step == 2 and not eq
    c2 = GOLD if hot else DIM if step == 1 else INK
    y = ROW0 + CH + GAP / 2
    add = txt(LEFT - 3, ROW0 + CH / 2 + 7.8, 'пары роликов = самокаты + 12', c1, 3.5, anchor='end')
    add += txt(LEFT - 3, y + 8.0, 'забрали 14 самокатов', c2, 3.5, anchor='end')
    add += txt(LEFT + CW + 2 + CW / 2, y + 1.3, '− 14', c2, 3.8)
    return s.replace('</svg>', add + '</svg>')

V['привезли 35 велосипедов и забрали 14 самокатов'] = fig(mom(), 'Два момента.')
V['вся строка момента 1 записана через одну букву b'] = fig(mom(1))
V['Пар роликов в момент 2 столько же, сколько в момент 1'] = fig(mom(2))
V['подставим в сумму количества из строки момента 2'] = fig(mom(2, eq=True))
save(V, 'T1pp_glava_08')
