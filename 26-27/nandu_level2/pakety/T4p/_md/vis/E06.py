"""Рисунки главы 6 «Куски всё длиннее»: лента 1, 2, 2, 3, 3, 3, …, число m напечатано m раз, всего 200 чисел."""
from ris import *

STOP, ASK = 200, 150
# лента по закону условия, целыми кусками; напечатаны только первые STOP чисел
full, m = [], 0
while len(full) < STOP:
    m += 1
    full += [m] * m
place = {n: v for n, v in enumerate(full, 1)}
last = lambda v: max(n for n in place if place[n] == v)
PAL = (BLUE, GREEN, VIOLET)
color = lambda v: PAL[(v - 1) % 3]


def kusok(p, q):
    """Места p…q ленты, у каждого куска своя заливка."""
    return [place[n] for n in range(p, q + 1)], [color(place[n]) for n in range(p, q + 1)]


V = {}

# условие: начало ленты, только числа и номера мест
W = 15 * CW
V['Аппарат печатает на длинной ленте числа в один ряд'] = fig(
    svg(strip([place[n] for n in range(1, 16)], dots=True), W + 6, CH, 'Первые пятнадцать мест ленты', mw=680),
    'Начало ленты, над клетками номера мест.')

# те же 15 мест: куски и их последние места
vals, fills = kusok(1, 15)
ends = [last(v) for v in range(1, 6)]
s = strip(vals, fills, hi=ends, dots=True)
for v, e in enumerate(ends, 1):
    s += brace((e - v) * CW + 0.8, e * CW - 0.8, CH + 1.2, str(v), color(v), up=False, size=3.8)
V['номер последнего места куска 5 = 1 + 2 + 3 + 4 + 5 = 15'] = fig(
    svg(s, W + 6, CH + 7, 'Лента разбита на куски, последние места 1, 3, 6, 10, 15 выделены', mw=680),
    'Под скобками номера кусков, последнее место каждого куска в золотой рамке.')

# место 150 между концами кусков 16 и 17
x = place[ASK]
p, q = last(x - 1) - 1, last(x)
vals, fills = kusok(p, q)
s = strip(vals, fills, start=p, hi=(last(x - 1), q), dots=True)
s += brace(2 * CW + 0.8, (q - p + 1) * CW - 0.8, CH + 7, f'кусок {x}: места {last(x - 1) + 1}–{q}', color(x), up=False, size=4)
cx = (ASK - p + .5) * CW
s += arrow(cx, CH + 6.2, cx, CH + 0.8, GOLD, uid='e06a')
V[f'место {ASK} лежит в куске {x}.'] = fig(
    svg(s, (q - p + 1) * CW + 6, CH + 14, 'Место 150 внутри куска 17', mw=760),
    f'Стрелка показывает место {ASK}.')

# обрезанный кусок 20
x = place[STOP]
p, q = last(x - 1) - 1, last(x)
vals = [place[n] if n <= STOP else '' for n in range(p, q + 1)]
fills = [color(place[n]) if n <= STOP else None for n in range(p, q + 1)]
s = strip(vals, fills, start=p, hi=(last(x - 1), STOP), dash=range(STOP + 1, q + 1))
done = STOP - last(x - 1)
s += brace(2 * CW + 0.8, (2 + done) * CW - 0.8, CH + 1.2, f'число {x} напечатано {done} раз', color(x), up=False, size=4)
s += brace((2 + done) * CW + 0.8, (q - p + 1) * CW - 0.8, CH + 1.2, 'не напечатано', MUT, up=False, size=4)
V[f'только на местах от {last(x - 1) + 1} до {STOP}'] = fig(
    svg(s, (q - p + 1) * CW, CH + 8, 'Кусок 20 обрезан на месте 200', mw=760),
    f'Печать остановили на месте {STOP}.')

save(V, 'T4p_glava_06', 'T4p_stranica.md')
