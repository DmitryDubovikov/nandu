from ris import *
LEFT, CW = 75, 44
cols = [('металлическая', BLUE), ('стеклянная', GREEN), ('деревянная', VIOLET)]
two = (f"<tspan x='{LEFT - 3}'>деревянная = 3/4 начальной деревянной</tspan>"
       f"<tspan x='{LEFT - 3}' dy='4.4'>металлическая = стеклянная + 12</tspan>")
rows = [('момент 1', 'всего 200', ['m', 'g', 'w']),
        ('момент 2', 'между действиями', ['m − 10', 'g', 'w + 10']),
        ('момент 3', two, ['m − 10', 'g + (w + 10) · 1/3', '(w + 10) · 2/3'])]
moves = [(0, 2, '10', '10 из металлической в деревянную'), (2, 1, 'треть', 'треть бусин в стеклянную')]


def T(step=None, eq=0):
    """eq = 0 — заполнение строки; 1, 2, 3 — номер уравнения, клетки которого обведены."""
    eqs = {1: ('all', None, ''),
           3: ([2], None, '') if eq == 2 else ([0, 1], (1, 0, '+ 12', True), '')}
    s = moments(cols, rows, moves, step=step, eq=bool(eq), eqs=eqs, cw=CW, left=LEFT,
                label='Таблица моментов: бусины в шкатулках' + (f', уравнение {eq}' if eq else ''))
    s = s.replace('>(2)<', {2: '>(2)<', 3: '>(3)<'}.get(eq, '>(2), (3)<'))
    if eq == 2:                       # вторая клетка уравнения (2) — деревянная шкатулка момента 1
        x, xr = LEFT + 2 * (CW + 2), LEFT + 2 * (CW + 2) + CW + 1.2
        extra = (f"<defs><marker id='e03q' viewBox='0 0 6 6' refX='5' refY='3' markerWidth='4' markerHeight='4' orient='auto'>"
                 f"<path d='M0 0L6 3L0 6z' fill='{GOLD}'/></marker></defs>"
                 f"<rect x='{x - 1.2}' y='8.8' width='{CW + 2.4}' height='14.4' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
                 f"<path d='M{xr} 16 C{xr + 12} 30 {xr + 12} 86 {xr + 1} 100' fill='none' stroke='{GOLD}' stroke-width='0.8' marker-end='url(#e03q)'/>"
                 + txt(xr + 13, 59.5, '· 3/4', GOLD, 4.0, '700', anchor='start'))
        s = s.replace('</svg>', extra + '</svg>')
    return s


V = {}
V['Мила переложила треть бусин деревянной шкатулки в стеклянную'] = fig(T(), 'Три момента.')
V['сколько бусин в момент 1 в металлической (metal)'] = fig(T(1))
V['Запишем уравнение момента 1 «всего 200»'] = fig(T(1, 1))
V['В стеклянной шкатулке всё как в момент 1'] = fig(T(2))
V['В металлической шкатулке всё как в момент 2'] = fig(T(3))
V['справа 3/4 от w из строки момента 1'] = fig(T(3, 2))
V['обе шкатулки берём из строки момента 3'] = fig(T(3, 3))
save(V, 'T1pp_glava_03')
