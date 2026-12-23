"""Рисунки задачи T6-50-1: дрон-почтальон, семь домов, перелёт на 2 или 3 дома."""
from ris import *

P = {'1': (26, 36), '2': (72.6, 18), '3': (16, 2), '4': (60, 50), '5': (104, 2), '6': (47.4, 18), '7': (94, 36)}
EDGES = [f'{a}{c}' for a in range(1, 8) for c in range(a + 1, 8) if c - a in (2, 3)]
S = Scheme(P, EDGES)


def dist(p, a, c):
    t = max(0, min(1, sum((p[i] - a[i]) * (c[i] - a[i]) for i in (0, 1)) / math.dist(a, c) ** 2))
    return math.dist(p, [a[i] + t * (c[i] - a[i]) for i in (0, 1)])


def cross(a, c, p, q):
    o = lambda u, v, w: (v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])
    return o(a, c, p) * o(a, c, q) < 0 and o(p, q, a) * o(p, q, c) < 0


for u, v in S.E:
    assert all(dist(P[n], P[u], P[v]) > S.r + 2 for n in P if n not in (u, v)), (u, v)
    assert not any(cross(P[u], P[v], P[a], P[c]) for a, c in S.E if not {a, c} & {u, v}), (u, v)


def houses(n):
    s = f"<line x1='0' y1='20' x2='{16 * n + 2}' y2='20' stroke='{DIM}' stroke-width='0.6'/>"
    for i in range(n):
        x = 3 + 16 * i
        s += (f"<path d='M{x} 20 V9 L{x + 6} 3 L{x + 12} 9 V20 Z' fill='none' stroke='{INK}' stroke-width='0.7' stroke-linejoin='round'/>"
              f"<text x='{x + 6}' y='16.4' fill='{LAB}' font-size='6' text-anchor='middle' font-weight='700'>{i + 1}</text>")
    return f"<svg viewBox='0 0 {16 * n + 2} 22' role='img' aria-label='Улица: семь домов в ряд' style='max-width:460px'>{s}</svg>"


V = {}
V['Как дрон может облететь улицу?'] = fig(houses(7), 'Семь домов на улице.')
V['каждый дом рисуем кружком, а каждый перелёт дрона отрезком'] = fig(
    S.draw(mw=420, aria='Схема ходов дрона между семью домами'), 'Схема ходов дрона.')
V['дома 3, 1, 4, 6 замкнутся в круг, и к дому 5 дрон не попадёт'] = fig(
    S.draw(red=['13', '14', '46', '36'], dim_rest=True, aria='Дома 3, 1, 4, 6 замкнуты в круг'),
    f"{b('Круг 3, 1, 4, 6', RED)}: из него к дому 5 не вылететь.")
V['дома 4, 2, 5, 7 замкнутся в круг, и к дому 3 дрон не попадёт'] = fig(
    S.draw(red=['24', '25', '57', '47'], dim_rest=True, aria='Дома 4, 2, 5, 7 замкнуты в круг'),
    f"{b('Круг 4, 2, 5, 7', RED)}: из него к дому 3 не вылететь.")
V['дома 3, 6, 4, 7, 5 идут в обходе подряд'] = fig(
    S.draw(gold=['36', '46', '47', '57'], marks=('1', '2'), dim_rest=True, aria='Дома 3, 6, 4, 7, 5 подряд, на концах 1 и 2'),
    f"{b('На концах дома 1 и 2')}; дом 6 между 3 и 4, дом 7 между 4 и 5.")
R = {'12': '1364752', '17': '1364257', '62': '6314752', '67': '6314257'}
pic = lambda k: (S.route(list(R[k])), ', '.join(R[k]))
V['Обход дрона с концами 1 и 2: 1, 3, 6, 4, 7, 5, 2'] = fig(S.route(list(R['12']), mw=340), 'Обход 1, 3, 6, 4, 7, 5, 2.')
V['Обход дрона с концами 1 и 7: 1, 3, 6, 4, 2, 5, 7'] = grid([pic('12'), pic('17')], 'Дома 2 и 7 поменялись местами.')
V['Обход дрона с концами 6 и 2: 6, 3, 1, 4, 7, 5, 2'] = grid([pic('12'), pic('62')], 'Дома 1 и 6 поменялись местами.')
V['Обход дрона с концами 6 и 7: 6, 3, 1, 4, 2, 5, 7'] = grid([pic('17'), pic('67')], 'Дома 1 и 6 поменялись местами.')
save(V, 'T6-50-1')
