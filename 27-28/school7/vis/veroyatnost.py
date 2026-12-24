#!/usr/bin/env python3
"""Иллюстрации учебника «Вероятность» (7 класс, пара 4) → math7_4_veroyatnost_uchebnik.vis.json (пишется целиком).

Статические иллюстрации и переходы SVG строятся здесь. Интерактивные опыты используют
соседние veroyatnost.js и veroyatnost.css. Оба файла встраиваются в HTML при сборке.
Запуск: python3 27-28/school7/vis/veroyatnost.py
"""
import json, math, os, random, re, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '26-27', 'school6', 'vis'))
import common
from common import (svg, fig, rect, line, path, dot, circle, frac, NumLine, g, turn, flip,
                    GOLD, BLUE, GREEN, RED, VIOLET, GREY, INK, MUTED, DARK)

MDP = os.path.join(HERE, '..', 'math7_4_veroyatnost_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math7_4_veroyatnost_uchebnik.vis.json')
MD = open(MDP).read()


def t(x, y, s, fill=MUTED, size=16, *a, **k):
    return common.t(round(x, 1), round(y, 1), s, fill, max(size, 15), *a, **k)


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()


def need(*ss):
    for s in ss:
        assert s in MD, f'нет в MD: {s!r}'


def box(x, y, w, h, col, op=0.35, sw=1.5, rx=0):
    return rect(round(x, 1), round(y, 1), round(w, 1), round(h, 1), col, col, sw, rx, extra=f" fill-opacity='{op}'")


def ln(x1, y1, x2, y2, col=MUTED, sw=2, extra=''):
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, extra)


def mov(d, body, dx, dy):
    """body уезжает на (dx, dy) в момент d."""
    return g('sl', round(d, 2), body, f';--to:translate({dx:.1f}px,{dy:.1f}px)')


def fr(x, y, f, col, size=17):
    return frac(round(x, 1), round(y, 1), f.numerator, f.denominator, col, size)


# ——— вступление ———

def v_shkala():
    need('| выпала шестёрка | 1 | 1/6 |', '| выпало чётное | 3 | 1/2 |')
    nl = NumLine(40, 400, 0, 1, 74)
    b = nl.axis(step=F(1, 6), arrow=False)
    for v, name, col in ((F(0), 'выпало 7', RED), (F(1, 6), 'шестёрка', GOLD), (F(1, 2), 'чётное', BLUE), (F(1), 'меньше 10', GREEN)):
        x = nl.x(v)
        b += dot(x, 74, 7, col) + t(min(max(x, 46), 392), 48 if v else 22, name, col, 16, weight=700)
        b += fr(x, 110, v, col) if v.denominator > 1 else t(x, 112, v, col, 19, weight=700)
    return fig(svg(440, 142, b, maxw=440), 'Чем дальше вправо отмечена точка, тем больше вероятность события.')


# ——— глава 1 ———

def v_monety():
    """Мысль: четыре равных исхода расходятся по трём игрокам, и Вере достаются два."""
    need('`P(монеты легли по-разному) = 2/4 = 1/2`')
    b, w, h = [], 92, 52
    X = {'Аня': 14, 'Вера': 122, 'Боря': 340}
    for nm, col, n in (('Аня', BLUE, 1), ('Вера', RED, 2), ('Боря', GREEN, 1)):
        ww = w * n + 16 * (n - 1) + 8
        b += [rect(X[nm] - 4, 108, ww, h + 8, 'none', col, 1.5, 10, extra=" stroke-dasharray='5 4'"),
              t(X[nm] - 4 + ww / 2, 194, nm + (': 2 из 4' if n == 2 else ''), col, 17, weight=700)]
    seen = 0
    for k, (p, q) in enumerate((a, c) for a in 'ОР' for c in 'ОР'):
        x = 14 + k * (w + 17)
        who = {'ОО': 'Аня', 'РР': 'Боря'}.get(p + q, 'Вера')
        tx = X[who] + (seen * (w + 16) if who == 'Вера' else 0)
        seen += who == 'Вера'
        card = (rect(x, 10, w, h, DARK, MUTED, 1.5, 9) + circle(x + 27, 36, 17, GOLD, 3) + t(x + 27, 42, p, INK, 18, weight=700)
                + circle(x + 65, 36, 17, MUTED, 3) + t(x + 65, 42, q, INK, 18, weight=700))
        b.append(mov(.8 + .5 * k, card, tx - x, 102))
    assert seen == 2
    return fig(svg(446, 204, ''.join(b), maxw=446), 'Карточки равны, а игроков трое. «По-разному» — это две карточки, а не одна.', fx=True)


def tablica(cell, w=6):
    """36 клеток: строка — первый (красный) кубик, столбец — второй (синий). cell(r, c) → (подпись, цвет, прозрачность)."""
    c0, x0, y0, b = 34, 46, 40, []
    for r in range(1, 7):
        b += [t(x0 - 16, y0 + (r - .5) * c0 + 6, r, RED, 17, weight=700), t(x0 + (r - .5) * c0, y0 - 12, r, BLUE, 17, weight=700)]
        for c in range(1, 7):
            s, col, op = cell(r, c)
            x, y = x0 + (c - 1) * c0, y0 + (r - 1) * c0
            b += [rect(x, y, c0, c0, col, GREY, 1, extra=f" fill-opacity='{op}'")]
            if s != '':
                b += [t(x + c0 / 2, y + c0 / 2 + 6, s, INK, 16, weight=700 if op else None)]
    return b, x0 + 6 * c0, y0 + 6 * c0


def v_summa():
    need('`P(сумма 7) = 6/36 = 1/6`', '`P(сумма 2) = 1/36`')
    b, x, y = tablica(lambda r, c: (r + c, GOLD if r + c == 7 else VIOLET if r + c == 2 else GREY, 0.6 if r + c in (2, 7) else 0))
    b += [box(x + 26, 70, 22, 22, GOLD, .6), t(x + 58, 87, 'сумма 7:', GOLD, 17, anchor='start'), t(x + 58, 109, '6 клеток', GOLD, 17, anchor='start'),
          box(x + 26, 150, 22, 22, VIOLET, .6), t(x + 58, 167, 'сумма 2:', VIOLET, 17, anchor='start'), t(x + 58, 189, '1 клетка', VIOLET, 17, anchor='start')]
    return fig(svg(410, y + 10, ''.join(b), maxw=410), 'Косой ряд семёрок задевает каждую строку — потому он и самый длинный.')


def v_gora():
    """Мысль: столбик суммы — это её косой ряд, поставленный стоймя."""
    b, c = [], 21
    x0, y0, X, base = 8, 40, 184, 172
    cnt = {}
    for r in range(1, 7):
        for k in range(1, 7):
            s = r + k
            i = cnt.get(s, 0)
            cnt[s] = i + 1
            x, y = x0 + (k - 1) * c, y0 + (r - 1) * c
            col = GOLD if s == 7 else VIOLET if s == 2 else BLUE
            cell = box(x, y, c, c, col, .55, 1) + t(x + c / 2, y + 16, s, INK, 15)
            b += [rect(x, y, c, c, 'none', GREY, 1, extra=" stroke-opacity='.4'"),
                  mov(.7 + (s - 2) * .3, cell, X + (s - 2) * 23.5 - x, base - (i + 1) * c - y)]
    assert [cnt[s] for s in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    for s in range(2, 13):
        b.append(t(X + (s - 2) * 23.5 + c / 2, base + 20, cnt[s], GOLD if s == 7 else MUTED, 15, weight=700 if s == 7 else None))
    b += [ln(X - 2, base, X + 11 * 23.5, base), t(X + 128, base + 42, 'сколько клеток у каждой суммы', MUTED, 15)]
    return fig(svg(446, 222, ''.join(b), maxw=446), 'Каждый косой ряд встал столбиком. Семёрка — вершина горы.', fx=True)


def v_noski():
    """Мысль: пара «первый, второй» и пара «второй, первый» — одна пара; таблица складывается пополам."""
    need('`7 · 6 : 2 = 21`', '`P(один цвет) = 9/21 = 3/7`')
    b, c, x0, y0 = [], 27, 40, 34
    sock = lambda i: 'б' if i < 3 else 'ч'
    low, up, same = '', '', 0
    for i in range(7):
        b += [t(x0 - 14, y0 + (i + .5) * c + 6, sock(i), MUTED, 16), t(x0 + (i + .5) * c, y0 - 8, sock(i), MUTED, 16),
              box(x0 + i * c, y0 + i * c, c, c, GREY, .25, 1)]
        for j in range(7):
            if i == j:
                continue
            eq = sock(i) == sock(j)
            cell = box(x0 + j * c, y0 + i * c, c, c, GREEN if eq else BLUE, .5 if eq else .2, 1)
            if j < i:
                low += cell
                same += eq
            else:
                up += cell
    assert same == 9
    p, q = (x0, y0), (x0 + 7 * c, y0 + 7 * c)
    # сгиб: сама верхняя половина едет, поэтому её место пустеет
    b += [low, flip(p, q, up, 1), ln(*p, *q, GOLD, 2),
          g('fi', 2.4, t(340, 74, 'сложили пополам:', MUTED, 16) + t(340, 100, 'пар 21', INK, 18, weight=700)),
          g('fi', 3, t(340, 144, 'одного цвета 9', GREEN, 18, weight=700) + fr(340, 176, F(9, 21), GREEN, 20))]
    return fig(svg(446, 234, ''.join(b), maxw=446), 'б — белый, ч — чёрный. Клетки «этот, потом тот» и «тот, потом этот» — одна и та же пара.', fx=True)


def v_dalamber():
    """Мысль: третий бросок-невидимка режет случай О пополам — он весил как два исхода."""
    need('`P(орёл выпал) = 3/4`')
    x0, w = 14, 408
    b = [t(x0, 18, 'как думал Д’Аламбер', MUTED, 16, anchor='start'), t(x0, 112, 'как на самом деле', MUTED, 16, anchor='start')]
    for k, (s, a, z, col) in enumerate((('О', 0, .5, GREEN), ('РО', .5, .75, GREEN), ('РР', .75, 1, RED))):
        b += [box(x0 + k * w / 3, 28, w / 3, 44, col, .2, 2), t(x0 + (k + .5) * w / 3, 57, s, INK, 19, weight=700)]
        part = box(x0 + k * w / 3, 28, w / 3, 44, col, .4, 2)
        sc = (z - a) * 3
        x = x0 + k * w / 3
        b.append(f"<g transform='translate({x:.1f},0)'>" + g('sl', .8, box(0, 28, w / 3, 44, col, .4, 2),
                 f';--to:matrix({sc:.4f},0,0,1,{x0 + a * w - x:.2f},94)') + '</g>')
    mid = lambda a, z: x0 + (a + z) / 2 * w
    b += [g('fi', 2, t(mid(.5, .75), 151, 'РО', INK, 19, weight=700) + t(mid(.75, 1), 151, 'РР', INK, 19, weight=700)),
          g('fo', 2.8, g('fi', 2, t(mid(0, .5), 151, 'О', INK, 19, weight=700))),
          g('fi', 2.8, ln(x0 + w / 4, 122, x0 + w / 4, 166, GREEN, 2, " stroke-dasharray='5 4'")
            + t(mid(0, .25), 151, 'ОО', INK, 19, weight=700) + t(mid(.25, .5), 151, 'ОР', INK, 19, weight=700))]
    b += [g('fi', 3.4, ''.join(fr(mid(k / 4, (k + 1) / 4), 194, F(1, 4), GREEN if k < 3 else RED) for k in range(4)))]
    return fig(svg(436, 222, ''.join(b), maxw=436), 'Случаев три, но ширина у них разная: в случае О спрятаны два исхода.', fx=True)


# ——— глава 2 ———

def v_hotya():
    """Мысль: строка и столбец накрывают угловую клетку дважды."""
    need('`P(хотя бы одна шестёрка) = 11/36`')
    n = sum(6 in (r, c) for r in range(1, 7) for c in range(1, 7))
    assert n == 11
    b, x, y = tablica(lambda r, c: ('', GREY, 0))
    c0, x0, y0 = 34, 46, 40
    row = ''.join(box(x0 + k * c0, y0 + 5 * c0, c0, c0, RED, .45, 1) for k in range(6))
    col = ''.join(box(x0 + 5 * c0, y0 + k * c0, c0, c0, BLUE, .45, 1) for k in range(6))
    b += [g('fi', .7, row + t(x + 20, 188, 'первый бросок —', RED, 16, anchor='start') + t(x + 20, 208, 'шестёрка: 6', RED, 16, anchor='start')),
          g('fi', 1.8, col + t(x + 20, 72, 'второй бросок —', BLUE, 16, anchor='start') + t(x + 20, 92, 'шестёрка: 6', BLUE, 16, anchor='start')),
          g('fi', 3, box(x0 + 5 * c0, y0 + 5 * c0, c0, c0, GOLD, .9, 2) + t(x0 + 5.5 * c0, y0 + 5.5 * c0 + 6, '×2', DARK, 16, weight=700)),
          g('fi', 3.6, t(x + 20, 140, '6 + 6 − 1 = 11', GOLD, 18, anchor='start', weight=700))]
    return fig(svg(410, y + 10, ''.join(b), maxw=410), 'Золотая клетка — общая: сложив строку и столбец, её берут дважды.', fx=True)


def v_dopolnenie():
    """Мысль: каждый бросок отрезает шестую часть от того, что ещё без шестёрки."""
    need('`P(хотя бы одна шестёрка) = 1 − 125/216 = 91/216`')
    x0, w, y = 14, 408, 40
    b = [box(x0, y, w, 46, GREY, .3, 2)]
    left, tot = F(1), 0
    for k, nm in enumerate(('1-й', '2-й', '3-й')):
        cut = left / 6
        xx = x0 + w * float(left - cut)
        n = int(cut * 216)
        tot += n
        b.append(g('fi', .7 + 1.1 * k, box(xx, y, w * float(cut), 46, GREEN, .55, 2) + t(xx + w * float(cut) / 2, y + 29, n, INK, 17, weight=700)
                   + t(xx + w * float(cut) / 2, y - 10, nm, GREEN, 15)))
        left -= cut
    assert tot == 91 and left * 216 == 125
    xl = w * 125 / 216
    b += [g('fi', 4, t(x0 + xl / 2, y + 29, '125 — ни одной шестёрки', INK, 16)
            + t(x0 + xl + (w - xl) / 2, y + 72, '36 + 30 + 25 = 91', GREEN, 17, weight=700)),
          t(x0 + xl / 2, y + 72, 'всего 216 исходов', MUTED, 16)]
    return fig(svg(436, 126, ''.join(b), maxw=436),
               'Каждый бросок отдаёт зелёному шестую часть серого остатка: первая шестёрка выпала в этом броске. Проще сосчитать остаток.', fx=True)


def v_dni():
    """Мысль: чем больше друзей уже сидит, тем меньше свободных дней у следующего."""
    need('`7 · 6 · 5 · 4 · 3 = 2520`')
    days, b, c, x0, y0 = ['пн', 'вт', 'ср', 'чт', 'пт', 'сб', 'вс'], [], 38, 84, 30
    taken = [3, 0, 5, 1, 6]
    for k, nm in enumerate(days):
        b.append(t(x0 + (k + .5) * c, 20, nm, MUTED, 16))
    p = F(1)
    for r, day in enumerate(taken):
        y, row = y0 + r * 36, t(x0 - 12, y0 + r * 36 + 22, f'{r + 1}-й друг', MUTED, 15, anchor='end')
        for k in range(7):
            busy = k in taken[:r]
            row += box(x0 + k * c, y, c, 32, RED if busy else GREEN, .3 if busy else .1, 1)
            row += t(x0 + (k + .5) * c, y + 22, '×', RED, 17) if busy else ''
        row += dot(x0 + (day + .5) * c, y + 16, 8, GOLD) + t(x0 + 7 * c + 14, y + 22, f'{7 - r} из 7', GREEN, 16, anchor='start', weight=700)
        p *= F(7 - r, 7)
        b.append(g('fi', .4 + .9 * r, row))
    assert p == F(360, 2401)
    return fig(svg(446, 216, ''.join(b), maxw=446), 'Чтобы дни не совпали, каждый новый друг обходит все занятые. Свободных остаётся всё меньше.', fx=True)


# ——— глава 3 ———

def v_derevo():
    need('`P(обе вишнёвые) = 3/5 · 2/4 = 6/20 = 3/10`', '`P(разные) = 3/5 · 2/4 + 2/5 · 3/4 = 6/20 + 6/20 = 3/5`')
    b, R = [], (34, 150)
    leaves = 0
    for (c1, y1, a) in (('в', 78, F(3, 5)), ('м', 222, F(2, 5))):
        col1 = RED if c1 == 'в' else GREEN
        b += [ln(*R, 150, y1, col1), t(80, (R[1] + y1) / 2 + (-14 if y1 < 150 else 26), f'{a.numerator}/{a.denominator}', INK, 17, weight=700)]
        for c2, dy in (('в', -34), ('м', 34)):
            left = (3 if c2 == 'в' else 2) - (c1 == c2)
            y2, col2 = y1 + dy, RED if c2 == 'в' else GREEN
            leaves += (tot := a * F(left, 4))
            kids = tot * 20
            b += [ln(150, y1, 272, y2, col2), t(210, (y1 + y2) / 2 + (-8 if dy < 0 else 22), f'{left}/4', INK, 17, weight=700),
                  circle(272, y2, 14, col2, 2, DARK), t(272, y2 + 6, c2, col2, 17, weight=700),
                  t(300, y2 + 6, f'{a.numerator}/5 · {left}/4 = {kids}/20', GOLD if c1 != c2 else MUTED, 17, anchor='start', weight=700 if c1 != c2 else None)]
        b += [circle(150, y1, 14, col1, 2, DARK), t(150, y1 + 6, c1, col1, 17, weight=700)]
    assert leaves == 1
    b += [dot(*R, 6, INK), t(150, 22, '1-я конфета', MUTED), t(272, 22, '2-я конфета', MUTED)]
    return fig(svg(446, 284, ''.join(b), maxw=446), 'в — вишнёвая, м — мятная. Золотым — два пути к разным конфетам.')


def v_kartochki():
    """Мысль: сортируем пары сначала по первой конфете, затем по второй."""
    b, R = [], (30, 128)
    G1 = {'в': (156, 74), 'м': (156, 192)}
    ends = {'вв': (306, 38), 'вм': (306, 100), 'мв': (306, 164), 'мм': (306, 224)}
    n = {'вв': 6, 'вм': 6, 'мв': 6, 'мм': 2}
    assert F(n['вв'], 20) == F(3, 10)
    for k, (x, y) in G1.items():
        b += [ln(R[0] + 34, R[1], x - 34, y, GREY, 1.5), t((R[0] + x) / 2, (R[1] + y) / 2 + (-14 if y < 128 else 26), '3/5' if k == 'в' else '2/5', INK, 16, weight=700)]
    for k, (x, y) in ends.items():
        g1 = G1[k[0]]
        b += [ln(g1[0] + 36, g1[1], x - 34, y, GREY, 1.5),
              t((g1[0] + x) / 2, (g1[1] + y) / 2 + (-10 if y < g1[1] else 22), {'вв': '2/4', 'вм': '2/4', 'мв': '3/4', 'мм': '1/4'}[k], INK, 16, weight=700),
              g('fi', 4.2, t(x + 38, y + 6, f'{n[k]} — ' + {'вв': 'обе вишнёвые', 'вм': 'разные', 'мв': 'разные', 'мм': 'обе мятные'}[k],
                             GOLD if k == 'вв' else MUTED, 16, anchor='start', weight=700 if k == 'вв' else None))]
    slot = lambda c, i, cols: (c[0] + (i % cols - (cols - 1) / 2) * 13, c[1] + (i // cols - .5) * 13)
    i, half = 0, {'в': 0, 'м': 0}
    for k in ('вв', 'вм', 'мв', 'мм'):
        for j in range(n[k]):
            s0 = (R[0] + (i % 4 - 1.5) * 13, R[1] + (i // 4 - 2) * 13)
            s1 = slot(G1[k[0]], half[k[0]], 6 if k[0] == 'в' else 4)
            s2 = slot(ends[k], j, 3)
            half[k[0]] += 1
            i += 1
            one = g('sl', 2.7, dot(*s0, 5, BLUE), f';--to:translate({s2[0] - s1[0]:.1f}px,{s2[1] - s1[1]:.1f}px)')
            b.append(mov(.8, one, s1[0] - s0[0], s1[1] - s0[1]))
    b += [t(38, 72, '20 пар', BLUE, 16, weight=700), g('fi', 3.7, t(156, 80, '12', RED, 19, weight=700) + t(156, 198, '8', GREEN, 19, weight=700) + t(30, 134, '20', BLUE, 19, weight=700))]
    return fig(svg(516, 252, ''.join(b), maxw=516), 'Каждая точка обозначает одну карточку с парой номеров. Верхняя ветка — вишнёвая конфета, нижняя — мятная.', fx=True)


def v_zhrebij():
    """Мысль: остаток переходит к следующему и режется уже на меньшее число частей."""
    need('`P(второй) = 4/5 · 1/4 = 1/5`', '`P(третий) = 4/5 · 3/4 · 1/3 = 1/5`')
    b, x0, w = [], 92, 340
    c = w / 5
    for k, nm in enumerate(('первый', 'второй', 'третий')):
        y, dl = 14 + k * 58, .5 + 1.9 * k
        blue = lambda n_, yy: box(x0 + n_ * c, yy, (5 - n_) * c, 38, BLUE, .25, 1.5)
        b.append(t(x0 - 12, y + 26, nm, MUTED, 16, anchor='end'))
        if k:
            b += [''.join(box(x0 + j * c, y, c, 38, GREY, .12, 1) for j in range(k)),
                  g('fi', dl - 1.3, mov(dl - 1.2, blue(k, y - 58), 0, 58))]
        else:
            b.append(blue(0, y))
        b.append(g('fi', dl, rect(round(x0 + k * c, 1), y, round(c, 1), 38, RED, RED, 1.5, extra=" fill-opacity='.75'")
                   + t(x0 + (k + .5) * c, y + 26, f'1/{5 - k}', INK, 17, weight=700)
                   + t(x0 + (k + 6) * c / 2, y + 26, f'длинная: {4 - k}/{5 - k}', INK, 16)))
    return fig(svg(446, 178, ''.join(b), maxw=446),
               'Синий остаток переходит к следующему. Красная доля остатка растёт, но сам остаток уменьшается. Каждый красный отрезок занимает пятую часть целой полосы.', fx=True)


def v_mysh():
    """Мысль: сначала пополам, потом слева на троих, справа на двоих."""
    need('к сыру приходится `2 + 3 = 5` частей из 12')
    b, root, mice, tot, i = [], (218, 40), [], 0, 0
    for bx, n, cheese in ((108, 3, 1), (330, 2, 0)):
        b.append(ln(*root, bx, 104, MUTED, 9))
        for k in range(n):
            x = bx + (k - (n - 1) / 2) * (72 if n == 3 else 92)
            m, good = 6 // n, k == cheese
            tot += m if good else 0
            b += [ln(bx, 104, x, 162, GOLD if good else MUTED, 7), g('fi', 4, t(x, 218, f'{m}, сыр' if good else m, GOLD if good else MUTED, 18, weight=700 if good else None))]
            for j in range(m):
                s0 = (root[0] + (i % 6 - 2.5) * 15, 34 + i // 6 * 15)
                s1 = (bx + ((k * m + j) % 3 - 1) * 15, 97 + (k * m + j) // 3 * 15)
                s2 = (x + (j - (m - 1) / 2) * 20, 184)
                i += 1
                mice.append(mov(.7, mov(2.5, dot(*s0, 6.5, GOLD if good else BLUE), s2[0] - s1[0], s2[1] - s1[1]), s1[0] - s0[0], s1[1] - s0[1]))
    assert tot == 5 and i == 12
    b += mice + [t(root[0], 20, '12 частей', BLUE, 17, weight=700)]
    return fig(svg(440, 230, ''.join(b), maxw=440), 'У каждого правого коридора три доли из двенадцати, у каждого левого — две.', fx=True)


# ——— глава 4 ———

def v_srednee():
    """Мысль: среднее — те же жетоны, разложенные поровну."""
    need('`14 : 4 = 3,5`')
    pr, b, u, base, cw = [10, 2, 2, 0], [], 15, 184, 58
    X = [24 + k * 76 for k in range(4)]
    halves = [(k, j) for k, p in enumerate(pr) for j in range(2 * p)]
    assert len(halves) == 28
    extra = [q for q in halves if q[1] >= 7]
    holes = [(k, j) for k, p in enumerate(pr) for j in range(2 * p, 7)]
    assert len(extra) == len(holes) == 13
    to = dict(zip(sorted(extra, key=lambda q: q[1]), holes))
    for i, (k, j) in enumerate(halves):
        y = base - (j + 1) * u / 2
        cell = rect(X[k], round(y + .5, 1), cw, u / 2 - 1, GOLD, 'none', 0, extra=" fill-opacity='.75'")
        if (k, j) in to:
            k2, j2 = to[k, j]
            cell = mov(1 + .12 * (19 - j), cell, X[k2] - X[k], (j - j2) * u / 2)
        b.append(cell)
    for k, nm in enumerate(('ОО', 'ОР', 'РО', 'РР')):
        b += [rect(X[k], base - pr[k] * u, cw, pr[k] * u, 'none', GREY, 1, extra=" stroke-dasharray='4 4'") if pr[k] else '',
              t(X[k] + cw / 2, base + 22, nm, MUTED, 17), t(X[k] + cw / 2, base + 44, pr[k], GOLD, 17, weight=700)]
    b += [ln(14, base, 322, base), ln(14, base - 4 * u, 322, base - 4 * u, RED, 2, " stroke-dasharray='6 4'"),
          t(332, base - 4 * u - 2, 'плата 4', RED, 17, anchor='start', weight=700),
          g('fi', 4, t(332, base - 30, 'поровну: 3,5', GREEN, 17, anchor='start', weight=700)), t(332, base + 44, 'призы', GOLD, 16, anchor='start')]
    return fig(svg(446, 236, ''.join(b), maxw=446), 'Те же 14 жетонов разложили поровну. До платы они не достают.', fx=True)


def v_spor():
    """Мысль: 30 жетонов из 30 клеток ровно заполняют 6 выплат по 5."""
    b, c, x0, y0, X, i = [], 26, 10, 34, 236, 0
    for r in range(1, 7):
        for k in range(1, 7):
            x, y = x0 + (k - 1) * c, y0 + (r - 1) * c
            win = r + k == 7
            b.append(box(x, y, c, c, GOLD if win else BLUE, .55 if win else .08, 1))
            if win:
                b.append(t(x + c / 2, y + 19, '5', INK, 16, weight=700))
            else:
                tx, ty = X + (i % 6) * 32 + 13, y0 + 13 + i // 6 * c
                b.append(dot(x + c / 2, y + c / 2, 5, BLUE, " fill-opacity='.25'"))
                b.append(mov(.8 + .06 * i, dot(x + c / 2, y + c / 2, 7, BLUE), tx - x - c / 2, ty - y - c / 2))
                i += 1
    assert i == 30
    for k in range(6):
        b.append(rect(X + k * 32, y0, 26, 5 * c, 'none', GOLD, 1.5, 6))
    b += [t(x0 + 3 * c, 20, '36 исходов', MUTED, 16), t(X + 93, 20, '6 выплат Оле по 5', GOLD, 16, weight=700),
          g('fi', 4.1, t(X + 93, y0 + 5 * c + 26, '30 жетонов — и там, и там', GREEN, 16, weight=700))]
    return fig(svg(446, 204, ''.join(b), maxw=446), 'Учтём каждый равновозможный исход один раз. Синие жетоны Оля отдала, золотые столбики — то, что ей заплатили.', fx=True)


# ——— глава 5: условная вероятность ———

def v_drakony():
    """Мысль: условие гасит строку или столбец, и целым становится остаток."""
    need('`P(летает, если огнедышащий) = 6/8 = 3/4`', '`P(огнедышащий, если летает) = 6/10 = 3/5`')
    b = []
    for k, (nm, col, keep, a, n) in enumerate((('если огнедышащий', GOLD, lambda f, l: f, 6, 8), ('если летает', BLUE, lambda f, l: l, 6, 10))):
        x0, y0, dl = 8 + k * 222, 62, .8 + 2 * k
        b += [t(x0 + 104, 18, nm, col, 17, weight=700), t(x0 + 52, 50, 'летают', MUTED, 15), t(x0 + 156, 50, 'не летают', MUTED, 15)]
        cnt = [0, 0]
        for r, row in enumerate(((6, 2), (4, 8))):
            for c, m in enumerate(row):
                on, both = keep(r == 0, c == 0), r == 0 and c == 0
                x, y = x0 + c * 104, y0 + r * 62
                cnt[1] += m * on
                cnt[0] += m * (on and both)
                dots = ''.join(dot(x + 17 + i % 4 * 23, y + (20 if m > 4 else 31) + i // 4 * 23, 7.5, GREEN if both else MUTED) for i in range(m))
                b.append(rect(x, y, 104, 62, 'none', GREY, 1))
                b.append(g('fi', dl, box(x, y, 104, 62, col, .16, 2)) + dots if on else g('fo', dl, dots, ';--o:.15'))
        assert cnt == [a, n]
        b.append(g('fi', dl + .8, t(x0 + 70, 220, f'{a} из {n}', INK, 17, weight=700) + fr(x0 + 136, 216, F(a, n), GREEN, 18)))
    return fig(svg(446, 246, ''.join(b), maxw=446),
               'Верхний ряд — огнедышащие, нижний — остальные. Шесть зелёных драконов одни и те же, а целое вокруг них разное.', fx=True)


def v_pesok():
    need('| было | 4/10 | 3/10 | 2/10 | 1/10 | 1 |', '| разделили на 6/10 | 0 | 1/2 | 1/3 | 1/6 | 1 |')
    x0, w, h, y1, y2 = 12, 420, 44, 34, 140
    m = [('каша', F(4, 10), RED), ('суп', F(3, 10), BLUE), ('пельмени', F(2, 10), VIOLET), ('торт', F(1, 10), GOLD)]
    left = sum(q for _, q, _ in m[1:])
    b, piece, new, a = [], '', '', F(0)
    for nm, q, col in m:
        x, ww = x0 + w * float(a), w * float(q)
        bl = rect(round(x, 2), y1, round(ww, 2), h, col, DARK, 1, extra=" fill-opacity='.75'")
        lab = t(x + ww / 2, y1 - 10, nm, col, 15, weight=700) + t(x + ww / 2, y1 + 28, f'{int(q * 10)}/10', INK, 16, weight=700)
        if nm == 'каша':
            b.append(g('fo', .9, bl + lab, ';--o:.15'))
        else:
            b.append(bl + lab)
            piece += rect(round(ww and (x - x0 - .4 * w), 2), 0, round(ww, 2), h, col, DARK, 1, extra=" fill-opacity='.9'")
            z, zz = x0 + w * float((a - F(4, 10)) / left), w * float(q / left)
            new += t(z + zz / 2, y2 + h + 18, nm, col, 15, weight=700) + fr(z + zz / 2, y2 + 21, q / left, INK, 16)
        a += q
    b.append(g('fi', 1.9, f"<g transform='translate({x0},{y1})'>" + g('sl', 2.1, f"<g transform='translate({.4 * w:.1f},0)'>{piece}</g>",
             f';--to:matrix({1 / float(left):.5f},0,0,1,{-.4 * w / float(left):.2f},{y2 - y1})') + '</g>'))
    b += [g('fi', 1.6, t(x0 + w * .7, y1 + h + 22, 'осталось 6/10', MUTED, 16)), g('fi', 3.4, new)]
    return fig(svg(444, 210, ''.join(b), maxw=444),
               'Каши не будет, и остаток растянули до целого. Все куски растянулись одинаково: суп как был втрое больше торта, так и остался.', fx=True)


def v_kot():
    need('`P(под кустом, если в саду) = 1/8 : 1/4 = 1/2`')
    x0, y0, a = 16, 34, 200
    q = a / 2

    def lay(x, y, w, h, op):
        return rect(x, y, w, h, GOLD, 'none', 0, extra=f" fill-opacity='{op}'")
    out = f"<path d='M{x0 + q},{y0} H{x0 + a} V{y0 + a} H{x0} V{y0 + q} H{x0 + q} Z' fill='{GOLD}' fill-opacity='.22'/>"
    b = [g('fo', .8, out, ';--o:0'), lay(x0, y0, q, q, .22), g('fi', 1.8, lay(x0, y0, q, q, .72)),
         rect(x0, y0, a, a, 'none', GREY, 1.5), rect(x0, y0, q, q, 'none', GREEN, 2.5),
         rect(x0, y0, q, q / 2, 'none', GREEN, 2, extra=" stroke-dasharray='6 4'"),
         t(x0 + q / 2, y0 + 31, 'куст', INK, 16, weight=700), t(x0 + q / 2, y0 + 81, 'сад', INK, 16, weight=700), t(x0 + 1.5 * q, y0 + 155, 'двор', MUTED, 16),
         t(334, 58, 'до новости куст —', MUTED, 16), fr(334, 88, F(1, 8), GOLD, 19),
         g('fi', 2.4, t(334, 156, 'кот в саду, и куст —', MUTED, 16) + fr(334, 186, F(1, 2), GREEN, 19))]
    return fig(svg(436, 246, ''.join(b), maxw=436),
               'Весь песок пересыпали в сад, и слой стал вчетверо толще. Всего песка по-прежнему 1.', fx=True)


def v_nezav():
    """Мысль: новость «больше 2» гасит чётных и нечётных поровну, поэтому доля стоит на месте."""
    need('| больше 1 | 2, 3, 4, 5, 6 | 3/5 |', '| больше 2 | 3, 4, 5, 6 | 2/4 |', '| больше 3 | 4, 5, 6 | 2/3 |')
    b, c, x0 = [], 40, 112
    for r in range(4):
        y, dl = 12 + r * 52, .7 + 1.2 * (r - 1)
        ev = [k for k in range(1, 7) if k > r and k % 2 == 0]
        p = F(len(ev), 6 - r)
        same = p == F(1, 2)
        b.append(t(x0 - 12, y + 25, f'больше {r}' if r else 'до новости', MUTED, 16, anchor='end'))
        for k in range(1, 7):
            col = GREEN if k % 2 == 0 else BLUE
            cell = box(x0 + (k - 1) * c, y, c - 3, 36, col, .45, 1.5, 6) + t(x0 + (k - 1) * c + 18, y + 25, k, INK, 18, weight=700)
            b.append(cell if k > r else g('fo', dl, cell, ';--o:.14'))
        lab = fr(x0 + 6 * c + 28, y + 19, p, GOLD if same else MUTED, 17)
        lab += t(x0 + 6 * c + 48, y + 25, 'та же', GOLD, 15, anchor='start') if same and r else ''
        b.append(g('fi', dl + .6, lab) if r else lab)
    return fig(svg(446, 222, ''.join(b), maxw=446), 'Зелёные — чётные. Новость «больше 2» убрала одно чётное и одно нечётное, и доля не изменилась.', fx=True)


# ——— глава 6 ———

def v_semi():
    """Мысль: три опроса гасят разные половинки, хотя новость звучит похоже."""
    need('`P(ММ, если старший — мальчик) = 1/2`', '`P(ММ, если есть мальчик) = 1/3`', '`P(ММ, если выбран мальчик) = 2/4 = 1/2`')
    b, fams = [], ['ММ', 'МД', 'ДМ', 'ДД']
    for k, f in enumerate(fams):
        b.append(t(150 + k * 78, 22, f, INK, 19, weight=700))
    for r, (nm, sub, keep) in enumerate((('а)', 'старший', lambda f, i: f[0] == 'М'), ('б)', 'хотя бы один', lambda f, i: 'М' in f),
                                    ('в)', 'случайный', lambda f, i: f[i] == 'М'))):
        y, dl = 40 + r * 52, .8 + 1.4 * r
        b += [t(8, y + 18, nm, GOLD, 17, anchor='start', weight=700), t(8, y + 36, sub, MUTED, 15, anchor='start')]
        cnt = [0, 0]
        for k, f in enumerate(fams):
            for i in (0, 1):
                on = keep(f, i)
                cnt[1] += on
                cnt[0] += on and f == 'ММ'
                cell = box(150 + k * 78 - 34 + i * 34, y, 33, 40, GREEN if f == 'ММ' else BLUE, .55, 1)
                b.append(cell if on else g('fo', dl, cell, ';--o:.15'))
        assert F(*cnt) == (F(1, 2), F(1, 3), F(1, 2))[r]
        b.append(g('fi', dl + .6, fr(440, y + 20, F(*cnt), GREEN, 16)))
    return fig(svg(462, 200, ''.join(b), maxw=460),
               'В первых двух опросах семья попадает в список целиком или не попадает вовсе. В третьем считаем половинки. Слева выбран старший, справа — младший. Зелёным отмечены семьи с двумя мальчиками.', fx=True)


def monti(rows, cap, res, fx=False):
    """rows: [(место приза, открытая коробка или None, подпись, цвет)]; fx — вычеркнутые строки гаснут."""
    b = [t(x, 20, s, MUTED, 16) for x, s in ((50, 'твоя'), (134, '2'), (214, '3'))]
    for r, (p, o, s, col) in enumerate(rows):
        y, q = 32 + r * 48, []
        for k in (1, 2, 3):
            x = 50 + (k - 1) * 82
            opened = o == k
            q.append(rect(x - 30, y, 60, 38, 'none' if opened else BLUE if k > 1 else GOLD, GREY if opened else BLUE if k > 1 else GOLD, 2, 5,
                          extra=" stroke-dasharray='5 4'" if opened else " fill-opacity='0.2'"))
            if p == k:
                q.append(t(x, y + 26, '★', RED if opened else GREEN, 22))
            elif opened:
                q.append(t(x, y + 25, 'пусто', MUTED, 15))
        lab = t(262, y + 25, s, col, 16, anchor='start', weight=700)
        q = ''.join(q)
        out = fx and p == o
        b.append(g('fo', 1, q, ';--o:.25') + g('fi', 1, lab) if out else q + (g('fi', 2.2, lab) if fx else lab))
    h = 32 + len(rows) * 48
    last = t(6, h + 18, res, INK, 17, anchor='start')
    b.append(g('fi', 3, last) if fx else last)
    return fig(svg(446, h + 28, ''.join(b), maxw=446), cap, fx=fx)


def v_monti():
    need('`P(приз, если менять) = 2/3`')
    return monti([(1, 3, 'менять — мимо', RED), (2, 3, 'менять — приз', GREEN), (3, 2, 'менять — приз', GREEN)],
                 '★ — приз. Три строки равновозможны. В первой ведущий мог открыть и коробку 2: на итог это не влияет.',
                 'менять выгодно в 2 строках из 3')


def v_pereezd():
    """Мысль: 2/3 чужих коробок не исчезают, когда одну открыли, — они собираются в оставшейся."""
    need('смена выигрывает ровно в тех партиях')
    b, u, base = [], 46, 158
    X = [40, 186, 306]
    for k, x in enumerate(X):
        col = GOLD if k == 0 else BLUE
        b.append(rect(x, base, 92, 34, 'none', col, 2, 5) if k < 2 else
                 g('fo', 1, rect(x, base, 92, 34, 'none', col, 2, 5), ';--o:.2') + g('fi', 1, t(x + 46, base + 23, 'пусто', MUTED, 16)))
        sand = box(x, base - 4 - u, 92, u, col, .55, 1.5) + fr(x + 46, base - 4 - u / 2, F(1, 3), INK, 16)
        b.append(sand if k < 2 else mov(1.9, sand, X[1] - x, -u))
    b += [t(X[0] + 46, base + 58, 'твоя', GOLD, 17, weight=700), t((X[1] + X[2] + 92) / 2, base + 58, 'две другие', BLUE, 17, weight=700),
          g('fi', 3.3, t(X[1] + 104, base - u + 2, 'вместе', GREEN, 16, anchor='start') + fr(X[1] + 178, base - u - 4, F(2, 3), GREEN, 20))]
    return fig(svg(436, 226, ''.join(b), maxw=436), 'Когда ведущий выбирает между пустыми коробками наугад, у твоей остаётся шанс 1/3. На другую закрытую коробку приходится 2/3.', fx=True)


def v_sto():
    """Мысль: 98 пустых гаснут, а 99/100 остаются на одной коробке."""
    b, c, x0, y0 = [], 20, 14, 12
    for i in range(100):
        x, y = x0 + i % 10 * c, y0 + i // 10 * c
        mine, last = i == 0, i == 67
        cell = rect(x + 2, y + 2, 16, 16, GOLD if mine else BLUE, 'none', 0, 3, extra=" fill-opacity='.8'")
        b.append(cell if mine or last else g('fo', round(.6 + (i * 37 % 100) * .022, 2), cell, ';--o:.1'))
    b += [t(238, 34, 'твоя:', GOLD, 17, anchor='start', weight=700), fr(326, 28, F(1, 100), GOLD, 18),
          g('fi', 3.4, t(238, 154, 'другая:', BLUE, 17, anchor='start', weight=700) + fr(336, 148, F(99, 100), GREEN, 20)
            + rect(x0 + 7 * c - 1, y0 + 6 * c - 1, 22, 22, 'none', GREEN, 2.5, 4))]
    return fig(svg(380, 224, ''.join(b), maxw=380), 'Ведущий открыл 98 пустых. Одну коробку он обошёл — и неспроста.', fx=True)


def v_zabyl():
    """Мысль: случай забывчивого ведущего теряет два исхода — ровно те, где менять было выгодно."""
    need('`P(приз, если менять) = 2/4 = 1/2`')
    rows = []
    for p in (1, 2, 3):
        for o in (2, 3):
            rows.append((p, o, *(('вычёркиваем', GREY) if p == o else ('менять — мимо', RED) if p == 1 else ('менять — приз', GREEN))))
    live = [r for r in rows if r[0] != r[1]]
    assert F(sum(r[3] == GREEN for r in live), len(live)) == F(1, 2)
    return monti(rows, 'Забывчивый ведущий может открыть и коробку с призом. Именно эти два исхода отпали.', 'осталось 4 строки, менять выгодно в 2', True)


# ——— глава 7: улика (квадрат 1 × 1: ширина — кого сколько, высота — у какой доли звенит) ———

def gnom(x, y, col):
    """Гном: колпак и лицо, центр (x, y)."""
    return path([(x - 7, y + 1), (x + 7, y + 1), (x, y - 10)], col, 1, fill=col) + circle(x, y + 4, 4.5, col, 1.5)


def v_gnomy():
    need('`P(болен, если звенит) = 9/18 = 1/2`')
    c0, x0, y0, b, cnt = 24, 14, 36, [], [0, 0]
    b += [t(4, 22, '10 больных', GOLD, 17, anchor='start', weight=700), t(x0 + 6.8 * c0, 22, '90 здоровых', BLUE, 17, weight=700),
          rect(x0, y0, c0, 10 * c0, 'none', GOLD, 1.5), rect(x0 + c0, y0, 9 * c0, 10 * c0, 'none', BLUE, 1.5)]
    mv = []
    for r in range(10):
        for k in range(10):
            x, y = x0 + (k + .5) * c0, y0 + (r + .5) * c0
            sick = k == 0
            on = r >= 1 if sick else r == 9
            col = GOLD if sick else BLUE
            if on:
                i = cnt[sick]
                cnt[sick] += 1
                b.append(gnom(x, y, col))
                tx, ty = 286 + i * 18, 132 if sick else 164
                mv.append(g('sl', 2.2, gnom(x, y, col), f';--to:translate({tx - x:.1f}px,{ty - y:.1f}px)'))
            else:
                b.append(g('fo', .8, gnom(x, y, col), ';--o:.13'))
    assert cnt == [9, 9]
    b += mv
    b += [g('fi', .8, t(358, 60, 'прибор молчал —', MUTED, 16) + t(358, 80, 'вычёркиваем', MUTED, 16)),
          g('fi', 3.6, t(358, 202, '9 больных из 18', INK, 17, weight=700) + fr(358, 236, F(9, 18), GREEN, 20))]
    return fig(svg(446, 286, ''.join(b), maxw=446), 'Золотые — больные, синие — здоровые. Доля ошибок мала, но толпа здоровых велика.', fx=True)


SX, SY, SS = 96, 34, 240            # квадрат 1 × 1


def polosy(p, hs, hw):
    """Квадрат и две полосы: p — доля больных, hs и hw — доля звонков у больных и у здоровых."""
    w = SS * p
    return (rect(SX, SY, SS, SS, DARK, GREY, 1.5) + ln(SX + w, SY, SX + w, SY + SS, GREY, 1.5),
            rect(round(SX, 1), round(SY + SS * (1 - hs), 1), round(w, 1), round(SS * hs, 1), GOLD, 'none', 0, extra=" fill-opacity='.85'"),
            rect(round(SX + w, 1), round(SY + SS * (1 - hw), 1), round(SS - w, 1), round(SS * hw, 1), BLUE, 'none', 0, extra=" fill-opacity='.75'"))


def v_kvadrat():
    need('`S(золотая) = 1/10 · 9/10 = 9/100`', '`S(синяя) = 9/10 · 1/10 = 9/100`')
    fon, gold, blue = polosy(.1, .9, .1)
    w = SS * .1
    c = (SX + w, SY + SS)
    strip = rect(SX, SY + SS * .1, w, SS * .9, GOLD, BLUE, 3, extra=" fill-opacity='.9'")
    b = [fon, gold, blue, t(12, 22, '1/10 — больные', GOLD, 16, anchor='start', weight=700), t(SX + 150, 22, '9/10 — здоровые', BLUE, 16, weight=700),
         t(48, 150, 'звенит', GOLD, 16), t(48, 170, 'у 9/10', GOLD, 16, weight=700),
         t(390, 256, 'звенит', BLUE, 16), t(390, 276, 'у 1/10', BLUE, 16, weight=700),
         turn(c, 90, strip, 1.4), g('fi', 3, t(SX + 132, 200, 'легла точно:', GREEN, 16, weight=700) + t(SX + 132, 222, 'площади равны', GREEN, 16, weight=700))]
    return fig(svg(446, 290, ''.join(b), maxw=446), 'Ширина — кого сколько, высота — у какой доли звенит. Звонок оставил от квадрата только две полосы.', fx=True)


def v_redko():
    need('| больны | 10 | 9 |', '| здоровы | 990 | 99 |', '`P(болен, если звенит) = 9/108 = 1/12`')
    b0, _, _ = polosy(.01, .9, .1)
    w, h = SS * .1, SS * .9
    gold = (f"<g transform='translate({SX},0)'>" + g('sl', 1.6, rect(0, SY + SS - h, w, h, GOLD, 'none', 0, extra=" fill-opacity='.9'"), ';--to:scale(.1,1)') + '</g>')
    blue = (f"<g transform='translate({SX + SS},0)'>" + g('sl', 1.6, rect(-SS * .9, SY + SS * .9, SS * .9, SS * .1, BLUE, 'none', 0, extra=" fill-opacity='.75'"), ';--to:scale(1.1,1)') + '</g>')
    b = [b0, blue, gold,
         g('fo', 1.6, t(SX + 14, 22, '1/10', GOLD, 16, weight=700)), g('fi', 2.6, t(SX + 6, 22, '1/100', GOLD, 16, weight=700)),
         g('fo', 1.6, t(226, 120, 'золотая среди двух полос:', MUTED, 15) + fr(226, 154, F(1, 2), GREEN, 20)),
         g('fi', 2.8, t(226, 120, 'золотая среди двух полос:', MUTED, 15) + fr(226, 154, F(9, 108), GREEN, 20))]
    return fig(svg(446, 290, ''.join(b), maxw=446), 'Доля больных уменьшилась в 10 раз, и золотая полоса похудела в 10 раз. Прибор прежний: высоты не изменились.', fx=True)


def v_sup():
    need('`P(болен, если звенит) = 3/100 : (3/100 + 27/100) = 3/30 = 1/10`')
    fon, gold, blue = polosy(.1, .3, .3)
    b = [fon, gold, blue, t(SX + 12, 22, '1/10', GOLD, 16, weight=700), t(SX + 132, 22, '9/10', BLUE, 16, weight=700),
         t(48, 232, 'у 3/10', GOLD, 16, weight=700), t(390, 232, 'у 3/10', BLUE, 16, weight=700),
         t(SX + 132, 130, 'граница идёт', MUTED, 16), t(SX + 132, 150, 'на том же месте', MUTED, 16)]
    return fig(svg(446, 290, ''.join(b), maxw=446), 'Полосы одной высоты вместе дают прямоугольник той же ширины. Золотого в нём прежняя доля.')


def v_vtoraya():
    need('| до проверки | 100 | 900 | 1/10 |', '| звенит первый прибор | 90 | 90 | 1/2 |', '| звенят оба | 81 | 9 | 9/10 |')
    x0, w, h, ys = 12, 420, 34, (28, 120, 212)
    rows, b = [(100, 900), (90, 90), (81, 9)], []
    seg = lambda x, y, ww, col, op: rect(round(x, 2), y, round(ww, 2), h, col, 'none', 0, extra=f" fill-opacity='{op}'")
    for k, (s, z) in enumerate(rows):
        y, tot = ys[k], s + z
        gs = w * s / tot
        lab = (t(x0, y - 9, ('до проверки', 'звенит первый', 'звенят оба')[k], MUTED, 16, anchor='start')
               + t(x0 + w, y - 9, f'больны {s} из {tot}', GOLD, 16, anchor='end', weight=700))
        if k == 0:
            b += [seg(x0, y, gs, GOLD, .3), seg(x0 + gs, y, w - gs, BLUE, .25), lab]
        else:
            ps, pz = rows[k - 1]
            pt, py = ps + pz, ys[k - 1]
            a, m, e = w * (ps - s) / pt, w * ps / pt, w * (ps + z) / pt      # что осталось: a…m золотое, m…e синее
            sc = w / (e - a)
            assert abs((m - a) * sc - gs) < 1e-6
            piece = seg(a, 0, m - a, GOLD, .9) + seg(m, 0, e - m, BLUE, .8)
            d = 1 + 2.2 * (k - 1)
            mark = f"<g transform='translate({x0},{py})'>{piece}</g>"
            b.append(mark if k == 1 else g('fi', d - .4, mark))
            dim = (lambda q: g('fo', d + 1.8, q, ';--o:.38')) if k == 1 else (lambda q: q)      # меркнет перед следующей проверкой
            b.append(dim(g('fi', d - .1, f"<g transform='translate({x0},{py})'>" + g('sl', d, piece, f';--to:translate({-a * sc:.2f}px,{y - py}px) scale({sc:.4f},1)') + '</g>')))
            b.append(g('fi', d + 1.1, lab))
    return fig(svg(446, 256, ''.join(b), maxw=446), 'Яркое остаётся после очередного звонка. Оно становится новым целым, поэтому растягивается на всю полосу.', fx=True)


# ——— глава 8 ———

def v_chastota():
    need('| орлов | 7 | 54 | 492 | 5051 |')
    r, h, pts, rec = random.Random(4), 0, [], []
    X = lambda i: 58 + 370 * math.log10(i) / 4
    Y = lambda f: 24 + 170 * (1 - f)
    for i in range(1, 10001):
        h += r.random() < .5
        if i <= 100 or i % max(1, i // 60) == 0 or i in (1000, 10000):
            pts.append((X(i), Y(h / i)))
        if i in (10, 100, 1000, 10000):
            rec.append((i, h))
    assert [v for _, v in rec] == [7, 54, 492, 5051]
    b = [ln(58, Y(0), 436, Y(0), MUTED, 1.5), ln(58, Y(0), 58, Y(1) - 8, MUTED, 1.5),
         ln(58, Y(.5), 436, Y(.5), GREEN, 2, " stroke-dasharray='6 4'"), t(50, Y(.5) + 5, '0,5', GREEN, 16, anchor='end'),
         t(50, Y(1) + 5, '1', MUTED, 16, anchor='end'), t(50, Y(0) + 5, '0', MUTED, 16, anchor='end'),
         path(pts, GOLD, 2.2, closed=False, extra=" class='dr' pathLength='100' style='--d:.4s;--dur:4.5s'")]
    for i, v in rec:
        b += [dot(X(i), Y(v / i), 5, GOLD), ln(X(i), Y(0), X(i), Y(0) + 6), t(min(X(i), 412), Y(0) + 24, f'{i:,}'.replace(',', ' ') if i > 9999 else i, MUTED, 16)]
    b += [t(246, Y(0) + 48, 'число бросков (каждое деление — в 10 раз больше)', MUTED, 15), t(66, 18, 'частота орлов', GOLD, 16, anchor='start')]
    return fig(svg(446, 252, ''.join(b), maxw=446), 'Та же запись бросков, что в таблице. Сначала частота скачет, потом прижимается к половине.', fx=True)


def v_uzko():
    """Мысль: та же единица массы собирается всё теснее вокруг половины."""
    need('| вероятность (примерно) | 0,656 | 0,965 | больше 0,999999 |')
    b, x0, w, H = [], 20, 300, 56
    X = lambda f: x0 + w * f
    for r, (n, s) in enumerate(((10, '0,656'), (100, '0,965'), (1000, 'почти 1'))):
        base, dl = 78 + r * 78, .3 + 1.3 * r
        pmf = [math.comb(n, k) / 2 ** n for k in range(n + 1)]
        top = max(pmf)
        near = sum(q for k, q in enumerate(pmf) if .4 <= k / n <= .6)
        assert abs(near - (.656, .965, 1)[r]) < 6e-4
        bars, bw = '', max(w / n * .8, 1.2)
        if n <= 100:
            for k, q in enumerate(pmf):
                if q / top > .004:
                    bars += rect(round(X(k / n) - bw / 2, 1), round(base - H * q / top, 1), round(bw, 1), round(H * q / top, 1),
                                 GREEN if .4 <= k / n <= .6 else GREY, 'none', 0)
        else:
            pts = [(X(k / n), base - H * q / top) for k, q in enumerate(pmf) if q / top > .004 and k % 3 == 0]
            bars = path([(pts[0][0], base)] + pts + [(pts[-1][0], base)], GREEN, 1, fill=GREEN)
        b.append(ln(x0 - 6, base, x0 + w + 6, base, MUTED, 1.5) + g('fi', dl, bars + t(338, base - 26, f'{n} бросков', MUTED, 15, anchor='start')
                 + t(338, base - 4, s, GREEN, 17, anchor='start', weight=700)))
    for f, s in ((0, '0'), (.4, '0,4'), (.6, '0,6'), (1, '1')):
        b.append(ln(X(f), 20, X(f), 238, GREY, 1, " stroke-dasharray='3 5'") + t(X(f), 256, s, MUTED, 15))
    b.append(t(X(.5), 276, 'частота орлов', MUTED, 15))
    return fig(svg(446, 284, ''.join(b), maxw=446), 'Зелёное — частота от 0,4 до 0,6. Чем больше бросков, тем теснее вероятность собирается у половины. Высоты у трёх картинок в разном масштабе.', fx=True)


def v_rastvor():
    """Мысль: золотые 10 на месте, но вся прежняя полоса сжимается, уступая место новым броскам."""
    need('`(10 + 500) : 1010 ≈ 0,505`')
    b, x0, w, hh = [], 14, 408, 30
    N = (10, 110, 1010)
    for k, (n, s) in enumerate(zip(N, ('первые 10 бросков', 'ещё 100', 'ещё 1000'))):
        y, new, dl = 30 + k * 66, (n - 10) // 2, .8 + 2 * (k - 1)
        g0, g1 = w * 10 / n, w * new / n
        lab = t(x0, y - 8, ('после: ' if k else '') + s, MUTED, 16, anchor='start')
        lab += t(x0 + w, y - 8, f'частота {(10 + new) / n:.3f}'.rstrip('0').rstrip('.').replace('.', ','), GREEN, 16, anchor='end', weight=700)
        if k:
            gold = rect(0, 0, w, hh, GOLD, 'none', 0, extra=" fill-opacity='.9'")
            b += [f"<g transform='translate({x0},{y - 66})'>" + g('fo', dl + 1.4, g('fi', dl - .3, g('sl', dl, f"<g transform='scale({10 / N[0] if k == 1 else 10 / N[k - 1]:.5f},1)'>{gold}</g>",
                  f';--to:matrix({(N[0] if k == 1 else N[k - 1]) / n:.5f},0,0,1,0,66)'))) + '</g>',
                  g('fi', dl + 1, lab + rect(x0, y, round(g0, 1), hh, GOLD, 'none', 0) + box(x0 + g0, y, g1, hh, BLUE, .4, 1) + box(x0 + g0 + g1, y, g1, hh, VIOLET, .3, 1)
                    + t(x0 + g0 + g1 / 2, y + 21, f'{new} орлов', INK, 16) + t(x0 + g0 + 1.5 * g1, y + 21, f'{new} решек', INK, 16))]
        else:
            b += [lab, box(x0, y, g0, hh, GOLD, .8, 0), t(x0 + w / 2, y + 21, '10 орлов', DARK, 17, weight=700)]
    return fig(svg(436, 206, ''.join(b), maxw=436),
               'Каждая полоса — все броски сразу. Золотые 10 орлов на месте, но занимают всё меньшую долю. (Поровну в новых бросках — для примера.)', fx=True)


# Сценарии включаются в страницу при сборке. Файлы работают и с file://, без сервера.
with open(os.path.join(HERE, 'veroyatnost.css')) as source:
    styles = source.read()
with open(os.path.join(HERE, 'veroyatnost.js')) as source:
    sections = re.split(r'^// @part (\w+)\s*$', source.read(), flags=re.M)
    scripts = dict(zip(sections[1::2], sections[2::2]))


scripts['conditional'] = scripts['sets']


def lab(name, title, caption, *helpers):
    def build():
        code = ''.join(scripts[part] for part in ('common', *helpers, name))
        return (f'<figure class="prb" data-lab="{name}" aria-label="{title}" hidden>'
                f'<style>{styles}</style>'
                f'<div class="lab-head"><span>Опыт</span><strong>{title}</strong></div>'
                f'<div class="lab-body"></div><figcaption>{caption}</figcaption>'
                '<script>(()=>{\n"use strict";\n' + code + '\nroot.hidden=false;\n})();</script></figure>')
    return build


FIGS = [
    ('Собери своё событие из граней кубика.', lab('event', 'Один бросок и одно событие',
     'Зелёным отмечены все подходящие грани. Золотая рамка показывает единственный выпавший исход.')),
    ('Сравни, как часто у каждого кубика выпадает шестёрка.', lab('dice', 'Два кубика с разными шансами',
     'Высота столбика показывает частоту, пунктир отмечает вероятность. В короткой серии они могут заметно различаться.')),
    ('Проверь на рисунке, какие числа подходят каждому условию.', lab('sets', 'Какие исходы подходят?',
     'Один исход изображён одним числом. Здесь мы считаем числа, площадь кругов роли не играет.')),
    ('Запиши догадку, потом двигай ползунок.', lab('birthday', 'Когда шанс совпадения превысит половину?',
     'По горизонтали отложено число людей. Учитываем совпадение хотя бы у одной пары.')),
    ('Предскажи, как изменятся шансы получить две вишнёвые', lab('candy', 'Что осталось в мешке?',
     'На первой развилке всегда пять конфет. Посмотри, как возвращение конфеты меняет вторую развилку.')),
    ('Подбери правила игры.', lab('fair', 'Какая плата будет честной?',
     'При одном орле приз равен 2, при двух решках — нулю.')),
    ('На графике обе линии начинаются с нуля.', lab('risk', 'Две ставки на одну монету',
     'По горизонтали идёт номер партии. Для обоих выигрышей шкала одна и та же.', 'graphs')),
    ('Поменяй на рисунке условие и вопрос местами.', lab('conditional', 'Что теперь считаем целым?',
     'При выборе условия остаётся только соответствующий круг. Считай числа внутри него.')),
    ('Режим «Открывает наугад» пригодится', lab('monty', 'Остаться или поменять?',
     'В каждом режиме ведётся свой счёт. После каждой партии с выбором сравниваем обе стратегии.')),
    ('Настрой свой Чихомер.', lab('bayes', 'Что мы узнали по звонку?',
     'В квадрате ширина показывает долю группы, высота яркой части — долю звонков в ней. Нижняя полоса показывает состав всех срабатываний.')),
    ('Теперь откроем первые пять букв по очереди.', lab('chains', 'Какие из 64 цепочек остались?',
     'Тусклые цепочки противоречат открытым буквам. Все оставшиеся цепочки равновозможны.')),
    ('Проверь на новых сериях.', lab('frequency', 'Как меняются частота и разница?',
     'По горизонтали — число бросков. От деления к делению число бросков увеличивается в десять раз. Ползунок меняет длину уже полученных серий.', 'graphs')),
    ('Вероятность любого события лежит между 0 и 1', v_shkala),
    ('У золотой монеты орёл и решка равновозможны', v_monety),
    ('Двойка стоит в одной клетке, семёрка', v_summa),
    ('Одинаковые суммы стоят по косым рядам.', v_gora),
    ('Вместе их 3 + 6 = 9.', v_noski),
    ('Случаев и правда три, но шансы у них разные.', v_dalamber),
    ('Проверим по таблице 36 исходов', v_hotya),
    ('Теперь списки не пересекаются', v_dopolnenie),
    ('Все дни разные. Первому подходит любой', v_dni),
    ('Нам подошла половина от трёх пятых всех карточек.', v_kartochki),
    ('P(разные) = 3/5 · 2/4 + 2/5 · 3/4 = 6/20 + 6/20 = 3/5', v_derevo),
    ('Если очередь дошла до второго, его риск равен', v_zhrebij),
    ('Шесть делится и на 3, и на 2.', v_mysh),
    ('В среднем мы теряем полжетона за партию.', v_srednee),
    ('Платят впятеро реже, зато впятеро больше.', v_spor),
    ('В числителе оба раза стоит число 6.', v_drakony),
    ('все кучки надо увеличить в одно', v_pesok),
    ('Толщину слоя называют плотностью вероятности', v_kot),
    ('Первая и третья подсказки увеличили вероятность', v_nezav),
    ('Семья ММ попадает в список из пункта б)', v_semi),
    ('смена выигрывает ровно в тех партиях', v_monti),
    ('Именно так получается распределение', v_pereezd),
    ('Возьми 100 коробок.', v_sto),
    ('Коробка оказалась пустой, поэтому два исхода', v_zabyl),
    ('Остались 9 больных и 9 здоровых.', v_gnomy),
    ('Площади равны: положи золотую полосу набок', v_kvadrat),
    ('Свойства прибора остались прежними.', v_redko),
    ('Было 1/10 и осталось 1/10.', v_sup),
    ('Как читать таблицу. В последнюю строку', v_vtoraya),
    ('Частота приблизилась к 1/2.', v_chastota),
    ('Лишние орлы не возвращают', v_rastvor),
    ('Для больших серий число подходящих цепочек вычислил компьютер.', v_uzko),
]

out, flat = {}, norm(MD)
for a, f in FIGS:
    assert flat.count(a) == 1, f'якорь встречается {flat.count(a)} раз: {a!r}'
    out[a] = f()
json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=1)
print('рисунков:', len(out))
