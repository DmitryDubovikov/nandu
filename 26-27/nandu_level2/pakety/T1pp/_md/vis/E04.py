import re
from ris import *
LEFT, CW = 66, 40
COLS = [('северный', BLUE), ('западный', GREEN), ('южный', VIOLET)]
TWO_SUB = (f"<tspan x='{LEFT - 3}'>всего 88</tspan>"
           f"<tspan x='{LEFT - 3}' dy='4.4'>западный = южный сначала + 21</tspan>")
def rows(first=''):
    return [('момент 1', first, ['n', 'w', 's']),
            ('момент 2', 'всего 140', ['n · 2/3 − 12', 'w + 12', 's + n · 1/3']),
            ('момент 3', TWO_SUB, ['n · 2/3 − 12', 'w + 12', '0'])]
MOVES = [[(0, 2, 'треть', 'треть в южный, 12 в западный'), (0, 1, '12', '')],
         (None, 2, 'продал всех', 'продал всех из южного')]
SAME = 'тоже всего 140'

class Eq(dict):
    """Уравнение момента с явной подписью номера: ris.moments берёт ['n'] и распаковывает тройку."""
    def __init__(self, n, *t): super().__init__(n=n); self.t = t
    def __iter__(self): return iter(self.t)
    def __getitem__(self, k): return self.t[k] if isinstance(k, int) else super().__getitem__(k)

ONE, TWO, TRI = Eq('(1)', 'all', None, ''), Eq('(2)', 'all', None, 'всего 88'), Eq('(2), (3)', [1], None, '')
def t(step=None, eq=False, eqs=None, first=''):
    s = moments(COLS, rows(first), MOVES, step, eq, eqs or {}, label='Таблица моментов: овцы в трёх загонах', cw=CW, left=LEFT)
    # подпись «12» — под своей стрелкой, иначе она касается стрелки «треть»
    s, k = re.subn(r"y='([\d.]+)'([^>]*>12<)", lambda m: f"y='{float(m[1]) + 7.4:.2f}'{m[2]}", s)
    assert k == 1
    return s

def box_row1(s):
    """Строки 1 и 2 заполнены, золотом обведена строка момента 1 (уравнение (1) пишется по ней)."""
    r = f"<rect x='{LEFT - 1.2}' y='8.8' width='{3 * CW + 6.4}' height='14.4' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
    # золотая подпись — у строки, по которой пишем, а не у последней заполненной
    for name, was, now in (('момент 2', GOLD, INK), ('всего 140', GOLD, INK), ('момент 1', INK, GOLD), (SAME, INK, GOLD), (r'\(1\)', INK, GOLD)):
        s = re.sub(rf"fill='{was}'([^>]*>{name}<)", rf"fill='{now}'\1", s)
    return s.replace('</svg>', r + '</svg>')

def arc_south(s):
    """Уравнение (3): южный загон момента 1 обведён, стрелка «+ 21» идёт от него к западному загону момента 3."""
    x = LEFT + 2 * (CW + 2); xr = x + CW + 1.2; xw = LEFT + CW + 2 + CW / 2
    s = re.sub(r"viewBox='0 0 (\S+) (\S+)'", lambda m: f"viewBox='0 0 {m[1]} {float(m[2]) + 9:g}'", s, count=1)
    return s.replace('</svg>',
        f"<defs><marker id='e04q' viewBox='0 0 6 6' refX='5' refY='3' markerWidth='4' markerHeight='4' orient='auto'><path d='M0 0L6 3L0 6z' fill='{GOLD}'/></marker></defs>"
        f"<rect x='{x - 1.2}' y='8.8' width='{CW + 2.4}' height='14.4' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
        f"<path d='M{xr} 16H{xr + 5}Q{xr + 8} 16 {xr + 8} 19V110Q{xr + 8} 113 {xr + 5} 113H{xw + 3}Q{xw} 113 {xw} 110V107.6' fill='none' stroke='{GOLD}' stroke-width='0.8' marker-end='url(#e04q)'/>"
        + txt(xr + 10, 59.5, '+ 21', GOLD, 4.0, '700', anchor='start') + '</svg>')

V = {}
V['фермер продал всех овец южного загона'] = fig(t(), 'Три момента.')
V['сколько овец в момент 1 в северном (north)'] = fig(t(1))
V['в северном стало ещё на 12 меньше, в западном'] = fig(t(2))
V['а в строке момента 1 слагаемые проще: n, w и s'] = fig(box_row1(t(2, True, {1: ONE}, SAME)))
V['В северном и в западном загонах всё как в момент 2'] = fig(t(3, False, {1: ONE}, SAME))
V['«всего 88» пишем только по строке момента 3'] = fig(t(3, True, {1: ONE, 3: TWO}, SAME))
V['западный загон берём из строки момента 3, южный'] = fig(arc_south(t(3, True, {1: ONE, 3: TRI}, SAME)))
save(V, 'T1pp_glava_04')
