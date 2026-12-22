import re
from ris import *
COLS = [('у глобуса', BLUE), ('у вазы', GREEN), ('у принтера', VIOLET)]
def rows(first='сначала'):
    return [('момент 1', first, ['g', 'v', 'p']),
            ('момент 2', 'всего 170, глобус = 2 · ваза', ['g − 16', 'v + 16', 'p']),
            ('момент 3', 'глобус + ваза = принтер + 34', ['g − 16', 'v + 16 + 24', 'p'])]
MOVES = [(0, 1, '16', 'от глобуса к вазе'), (None, 1, '+ 24', 'принёс 24 к вазе')]

ALL = ('all', None, '')
TWICE = ([0, 1], (1, 0, '· 2', True), '')
def t(step=None, eq=False, eqs=None, first='сначала'):
    return moments(COLS, rows(first), MOVES, step, eq, eqs or {}, label='Таблица моментов: тетради в трёх стопках', left=62)

def box_row1(s):
    """Строки 1 и 2 заполнены, золотом обведена строка момента 1: уравнение (1) пишется по ней."""
    r = (f"<rect x='60.8' y='8.8' width='126.4' height='14.4' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>")
    for name, was, now in (('момент 2', GOLD, INK), ('всего 170, глобус = 2 · ваза', GOLD, INK),
                           ('момент 1', INK, GOLD), ('тоже всего 170', INK, GOLD), (r'\(1\)', INK, GOLD)):
        s, k = re.subn(rf"fill='{was}'([^>]*>{name}<)", rf"fill='{now}'\1", s)
        assert k == 1, name
    return s.replace('</svg>', r + '</svg>')

V = {}
T = 'тоже всего 170'
V['три столбца — три стопки тетрадей, между строками — действия учителя'] = fig(t(), 'Три момента.')
V['сколько тетрадей в момент 1 у глобуса (globe)'] = fig(t(1))
V['У принтера всё как в момент 1'] = fig(t(2))
V['В строке момента 1 слагаемые проще ⇒ складываем g, v и p'] = fig(box_row1(t(2, True, {1: ALL}, T)))
V['оба количества берём из строки момента 2, это g − 16 и v + 16'] = fig(t(2, True, {1: ALL, 2: TWICE}, T))
V['У глобуса и у принтера всё как в момент 2'] = fig(t(3, False, {1: ALL, 2: TWICE}, T))
V['вместе на 34 тетради больше, чем в стопке у принтера» ⇒ все три количества'] = fig(t(3, True, {1: ALL, 2: TWICE, 3: ALL}, T))
save(V, 'T1pp-30-1')
