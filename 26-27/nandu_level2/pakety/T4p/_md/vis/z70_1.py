"""T4p-70-1: стеллаж, 4 строки, числа 1, 2, 3, …; нечётный столбец сверху вниз, чётный снизу вверх; чисел в столбцах
по очереди 4, 3, 2, они занимают верхние строки. Числа ставит программа по схеме условия, подряд от столбца 1."""
from ris import *

T, num = {}, 0
for x in range(1, 700):
    h = (4, 3, 2)[(x - 1) % 3]
    for r in (range(1, h + 1) if x % 2 else range(h, 0, -1)):
        num += 1
        T[r, x] = num
val = lambda r, x: T.get((r, x), '')
kol = lambda x: sum((r, x) in T for r in range(1, 5))
V = {}

V['На складе вдоль длинной стены стоит стеллаж с четырьмя полками'] = fig(
    svg(table(4, 8, val, dots=True), 8 * CW + 6, 4 * CH, 'Таблица 4 × 8 с числами от 1 до 25', mw=560),
    'Слева номера строк, сверху номера столбцов.')


def priznaki(same):
    """Столбцы 1–8 без чисел: занятые клетки, стрелка направления, под столбцом количество; same обведены."""
    w, h, gap = 7, 5, 5
    X = lambda x: (x - 1) * (w + gap)
    s = ''
    for x in range(1, 9):
        on, k = x in same, kol(x)
        g, b = (GOLD, BLUE) if on else (MUT, MUT)
        s += txt(X(x) + w / 2, -2.2, x, g, 3.2, '700' if on else '400')
        for r in range(1, 5):
            busy = (r, x) in T
            s += rect(X(x), (r - 1) * h, w, h, g if busy else None, 0.35 if on else 0.2, DIM)
        y1, y2 = (0.8, k * h - 0.8) if T[1, x] < T[2, x] else (k * h - 0.8, 0.8)
        s += arrow(X(x) + w / 2, y1, X(x) + w / 2, y2, b, 0.8, uid=f'p{x}')
        s += txt(X(x) + w / 2, 4 * h + 5, '↓' if T[1, x] < T[2, x] else '↑', b, 4, '700')
        s += txt(X(x) + w / 2, 4 * h + 10.5, k, g, 4, '700')
        if on:
            s += rect(X(x) - 1.6, -6, w + 3.2, 4 * h + 18.5, None, stroke=GOLD, sw=0.8, rx=1.2)
    for y, t, c in ((-2.2, 'столбец', MUT), (4 * h + 5, 'числа растут', BLUE), (4 * h + 10.5, 'сколько чисел', GOLD)):
        s += txt(-4, y, t, c, 3.2, '600', 'end')
    i, j = same
    s += brace(X(i) + w / 2, X(j) + w / 2, -6, 'та же схема через 6 столбцов')
    return svg(s, 8 * (w + gap) - gap, 4 * h + 13, 'Направление и количество чисел в столбцах 1–8', mw=560, x=-30, y=-14)


V['направление и количество чисел вместе повторяются через 6 столбцов'] = fig(
    priznaki((1, 7)), 'Столбец 7 устроен как столбец 1.')

s = table(4, 8, val, lambda r, x: GOLD if x in (1, 7) and (r, x) in T else None, dots=True)
s += arrow(.5 * CW, -6, 6.5 * CW, -6, bend=8, uid='r') + txt(3.5 * CW, -11.6, '+ 18', GOLD, 4, '700')
V['в каждой строке число столбца 7 на 18 больше числа столбца 1'] = fig(
    svg(s, 8 * CW + 6, 4 * CH, 'Столбцы 1 и 7 выделены, числа больше на 18', mw=560, y=-16),
    'Столбцы 1 и 7: то же место, число на 18 больше.')


def daleko(hot, x1, x2, label, uid):
    """Столбцы 1–6 и далёкий столбец x2 справа; hot — выделенные строки, дуга от столбца x1 к x2."""
    X2 = 6 * CW + 14
    h = lambda r, x: r in hot and x in (x1, x2)
    f = lambda r, x: GOLD if h(r, x) else None
    col = lambda r, x: None if h(r, x) else MUT
    s = table(4, 6, val, f, col, hi=h) + txt(6 * CW + 7, 2 * CH + 1.4, '…', MUT, 5)
    s += table(4, 1, val, f, col, x0=X2, cstart=x2, hi=h, rowlab=False)
    if len(hot) == 1:                       # одна клетка: пунктир в просвете показывает ту же строку
        y = (hot[0] - .5) * CH
        s += (f"<path d='M{6 * CW + 0.8} {y}H{X2 - 0.8}' stroke='{GOLD}' stroke-width='0.7' "
              f"stroke-dasharray='1.4 1'/>")
    p, q = (x1 - .5) * CW, X2 + CW / 2
    s += arrow(p, -6, q, -6, bend=8, uid=uid) + txt(min((p + q) / 2, X2 + CW - 22), -12, label, GOLD, 3.6, '700')
    return svg(s, X2 + CW, 4 * CH, label, mw=520, y=-17)


for v, n in ((16, 38), (18, 112)):          # опорные места берутся из построенной таблицы
    r, x = next(p for p in T if T[p] == v)
    N = v + 18 * n
    assert T[r, x + 6 * n] == N
    V[f'Место {N}: строка {r}'] = fig(daleko([r], x, x + 6 * n, f'{n} периодов: + {n} · 18', f'm{v}'),
                                      f'{v} и {N} в одной строке.')
V['Числа столбца 52 сверху вниз'] = fig(daleko([1, 2, 3, 4], 4, 52, '8 периодов: + 8 · 18', 'k'), 'Столбец 4 и столбец 52.')
save(V, 'T4p-70-1', '_md/T4p-70.md')
