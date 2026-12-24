#!/usr/bin/env python3
"""Иллюстрации учебника «Вероятность» (7 класс, пара 4) → math7_4_veroyatnost_uchebnik.vis.json (пишется целиком).

Числа на рисунках вычисляются здесь и сверяются через need с текстом MD. Анимаций нет: ни одна мысль движения не требует.
Запуск: python3 27-28/school7/vis/veroyatnost.py
"""
import json, math, os, random, re, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '26-27', 'school6', 'vis'))
import common
from common import (svg, fig, rect, line, path, dot, circle, frac, NumLine,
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
    return fig(svg(440, 142, b, maxw=440), 'Чем правее событие, тем чаще его стоит ждать.')


# ——— глава 1 ———

def v_monety():
    need('`P(монеты легли по-разному) = 2/4 = 1/2`')
    b, w = [], 104
    for k, (p, q) in enumerate((a, c) for a in 'ОР' for c in 'ОР'):
        x = 10 + k * (w + 4)
        who, col = {'ОО': ('Аня', BLUE), 'РР': ('Боря', GREEN)}.get(p + q, ('Вера', RED))
        b += [box(x, 8, w, 108, col, 0.12, 2, 10), circle(x + 30, 48, 20, GOLD, 3), t(x + 30, 55, p, INK, 20, weight=700),
              circle(x + 74, 48, 20, MUTED, 3), t(x + 74, 55, q, INK, 20, weight=700), t(x + w / 2, 102, who, col, 18, weight=700)]
    return fig(svg(446, 124, ''.join(b), maxw=446), 'Четыре карточки равны. «По-разному» — это две карточки, а не одна.')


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


def v_dalamber():
    need('`P(орёл выпал) = 3/4`')
    b, x0, w = [], 14, 408
    y = 30
    b += [t(x0 + w / 4, 20, 'первый бросок: О', GREEN, 16), t(x0 + 3 * w / 4, 20, 'первый бросок: Р', MUTED, 16)]
    for a, z, s, col in ((0, .5, 'О', GREEN), (.5, .75, 'РО', GREEN), (.75, 1, 'РР', RED)):
        b += [box(x0 + a * w, y, (z - a) * w, 50, col, .3, 2), t(x0 + (a + z) / 2 * w, y + 32, s, INK, 20, weight=700),
              fr(x0 + (a + z) / 2 * w, y + 78, F(z - a), col)]
    return fig(svg(436, 134, ''.join(b), maxw=436), 'Случаев три, но ширина у них разная: О занимает место сразу двух исходов, ОО и ОР.')


# ——— глава 2 ———

def v_hotya():
    need('`P(хотя бы одна шестёрка) = 11/36`')
    n = [0]

    def cell(r, c):
        n[0] += 6 in (r, c)
        if r == c == 6:
            return '×2', GOLD, .8
        return ('', RED, .45) if r == 6 else ('', BLUE, .45) if c == 6 else ('', GREY, 0)
    b, x, y = tablica(cell)
    assert n[0] == 11
    b += [t(x + 20, 80, 'второй бросок —', BLUE, 16, anchor='start'), t(x + 20, 100, 'шестёрка', BLUE, 16, anchor='start'),
          t(x + 20, 178, 'первый бросок —', RED, 16, anchor='start'), t(x + 20, 198, 'шестёрка', RED, 16, anchor='start'),
          t(x + 20, 232, '6 + 6 − 1 = 11', GOLD, 18, anchor='start', weight=700)]
    return fig(svg(410, y + 10, ''.join(b), maxw=410), 'Золотая клетка — общая: сложив строку и столбец, её берут дважды.')


def v_dopolnenie():
    need('`P(хотя бы одна шестёрка) = 1 − 125/216 = 91/216`')
    x0, w, k = 14, 408, 125 / 216
    b = [box(x0, 34, w * k, 46, GREY, .5, 2), box(x0 + w * k, 34, w * (1 - k), 46, GREEN, .4, 2),
         t(x0 + w * k / 2, 63, '125 исходов', INK, 17), t(x0 + w * (1 + k) / 2, 63, '91 исход', INK, 17, weight=700),
         t(x0 + w * k / 2, 22, 'ни одной шестёрки', MUTED, 17), t(x0 + w * (1 + k) / 2, 22, 'хотя бы одна', GREEN, 17, weight=700),
         t(x0 + w / 2, 106, 'вместе 216 исходов — единица', MUTED, 16)]
    return fig(svg(436, 118, ''.join(b), maxw=436), 'Серую часть сосчитать легко. Зелёная — всё, что осталось.')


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


def v_zhrebij():
    need('`P(второй) = 4/5 · 1/4 = 1/5`', '`P(третий) = 4/5 · 3/4 · 1/3 = 1/5`')
    b, x0, w = [], 92, 340
    names = ['первый', 'второй', 'третий']
    for k, nm in enumerate(names):
        y, c = 14 + k * 58, w / 5
        b.append(t(x0 - 12, y + 26, nm, MUTED, 16, anchor='end'))
        for j in range(5):
            col, op = (GREY, .15) if j < k else (RED, .6)
            if j <= k:
                b.append(box(x0 + j * c, y, c, 38, col, op, 1.5))
        b.append(box(x0 + (k + 1) * c, y, (4 - k) * c, 38, BLUE, .25, 1.5))
        b.append(t(x0 + (k + .5) * c, y + 26, f'1/{5 - k}' if k else '1/5', INK, 17, weight=700))
        b.append(t(x0 + (k + 6) * c / 2, y + 26, f'длинная: {4 - k}/{5 - k}', BLUE, 16))
    return fig(svg(446, 178, ''.join(b), maxw=446),
               'Дробь — доля от того, что ещё не решено. Доля растёт, остаток тает, а красный кусок у всех один и тот же.')


def v_mysh():
    need('к сыру пришли `2 + 3 = 5` мышей из 12')
    b, root = [], (218, 34)
    tot = 0
    for bx, n, cheese in ((108, 3, 1), (330, 2, 0)):
        b += [ln(*root, bx, 92, MUTED, 9), t(bx + (-30 if bx < 200 else 30), 74, '6', BLUE, 20, weight=700)]
        for k in range(n):
            x = bx + (k - (n - 1) / 2) * (72 if n == 3 else 92)
            m = 6 // n
            ok = k == cheese
            tot += m if ok else 0
            b += [ln(bx, 92, x, 150, GOLD if ok else MUTED, 7), dot(bx, 92, 6, INK)]
            for j in range(m):
                b.append(dot(x + (j - (m - 1) / 2) * 20, 172, 8, GOLD if ok else GREY))
            b.append(t(x, 208, f'{m}, сыр' if ok else m, GOLD if ok else MUTED, 18, weight=700 if ok else None))
    assert tot == 5
    b += [dot(*root, 7, INK), t(root[0], 20, '12 мышей', BLUE, 18, weight=700)]
    return fig(svg(440, 220, ''.join(b), maxw=440), 'В правые коридоры мышей попадает больше: там их делят на двоих, а не на троих.')


# ——— глава 4 ———

def v_srednee():
    need('`14 : 4 = 3,5`')
    pr, b, u, base = [10, 2, 2, 0], [], 15, 184
    assert F(sum(pr), 4) == F(7, 2)
    for k, (p, nm) in enumerate(zip(pr, ('ОО', 'ОР', 'РО', 'РР'))):
        x = 16 + k * 48
        for j in range(p):
            b.append(box(x, base - (j + 1) * u, 38, u - 2, GOLD, .6, 1))
        b += [t(x + 19, base + 22, nm, MUTED, 17), t(x + 19, base - p * u - 8, p, GOLD, 17, weight=700)]
        x += 224
        b.append(box(x, base - 3.5 * u, 46, 3.5 * u, GREEN, .45, 1.5))
    b += [ln(232, base - 4 * u, 440, base - 4 * u, RED, 2, " stroke-dasharray='6 4'"),
          t(336, base - 4 * u - 10, 'плата 4', RED, 17), t(336, base + 22, 'поровну: по 3,5', GREEN, 17, weight=700),
          ln(10, base, 212, base), ln(234, base, 438, base)]
    return fig(svg(446, 214, ''.join(b), maxw=446), 'Те же 14 жетонов, только разложены поровну. До платы они не достают.')


# ——— глава 5 ———

def v_semi():
    need('`P(ММ, если старший — мальчик) = 1/2`', '`P(ММ, если есть мальчик) = 1/3`', '`P(ММ, если выбран мальчик) = 2/4 = 1/2`')
    b, fams = [], ['ММ', 'МД', 'ДМ', 'ДД']
    for k, f in enumerate(fams):
        b.append(t(150 + k * 78, 22, f, INK, 19, weight=700))
    for r, (nm, sub, keep) in enumerate((('а)', 'старший', lambda f, i: f[0] == 'М'), ('б)', 'хотя бы один', lambda f, i: 'М' in f),
                                    ('в)', 'случайный', lambda f, i: f[i] == 'М'))):
        y = 40 + r * 52
        b += [t(8, y + 18, nm, GOLD, 17, anchor='start', weight=700), t(8, y + 36, sub, MUTED, 15, anchor='start')]
        cnt = [0, 0]
        for k, f in enumerate(fams):
            for i in (0, 1):
                on = keep(f, i)
                cnt[1] += on
                cnt[0] += on and f == 'ММ'
                b.append(box(150 + k * 78 - 34 + i * 34, y, 33, 40, (GREEN if f == 'ММ' else BLUE) if on else GREY, .55 if on else .1, 1))
        assert F(*cnt) == (F(1, 2), F(1, 3), F(1, 2))[r]
        b.append(fr(440, y + 20, F(*cnt), GREEN, 16))
    return fig(svg(462, 200, ''.join(b), maxw=460),
               'Каждая семья — две половинки: выбран старший, выбран младший. Закрашено то, что осталось после опроса, зелёным — два мальчика.')


def monti(rows, cap, res):
    """rows: [(место приза, открытая коробка или None, подпись, цвет)]"""
    b = [t(x, 20, s, MUTED, 16) for x, s in ((50, 'твоя'), (134, '2'), (214, '3'))]
    for r, (p, o, s, col) in enumerate(rows):
        y = 32 + r * 48
        for k in (1, 2, 3):
            x = 50 + (k - 1) * 82
            opened = o == k
            b.append(rect(x - 30, y, 60, 38, 'none' if opened else BLUE if k > 1 else GOLD, GREY if opened else BLUE if k > 1 else GOLD, 2, 5,
                          extra=" stroke-dasharray='5 4'" if opened else " fill-opacity='0.2'"))
            if p == k:
                b.append(t(x, y + 26, '★', RED if opened else GREEN, 22))
            elif opened:
                b.append(t(x, y + 25, 'пусто', MUTED, 15))
        b.append(t(262, y + 25, s, col, 16, anchor='start', weight=700))
    h = 32 + len(rows) * 48
    b.append(t(6, h + 18, res, INK, 17, anchor='start'))
    return fig(svg(446, h + 28, ''.join(b), maxw=446), cap)


def v_monti():
    need('`P(приз, если менять) = 2/3`')
    return monti([(1, 3, 'менять — мимо', RED), (2, 3, 'менять — приз', GREEN), (3, 2, 'менять — приз', GREEN)],
                 '★ — приз. Три строки равновозможны. В первой ведущий мог открыть и коробку 2: на итог это не влияет.',
                 'менять выгодно в 2 строках из 3')


def v_zabyl():
    need('`P(приз, если менять) = 2/4 = 1/2`')
    rows = []
    for p in (1, 2, 3):
        for o in (2, 3):
            rows.append((p, o, *(('вычёркиваем', GREY) if p == o else ('менять — мимо', RED) if p == 1 else ('менять — приз', GREEN))))
    live = [r for r in rows if r[0] != r[1]]
    assert F(sum(r[3] == GREEN for r in live), len(live)) == F(1, 2)
    return monti(rows, 'Забывчивый ведущий может открыть и коробку с призом. Именно эти два исхода отпали.', 'осталось 4 строки, менять выгодно в 2')


# ——— глава 6 ———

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
         path(pts, GOLD, 2.2, closed=False)]
    for i, v in rec:
        b += [dot(X(i), Y(v / i), 5, GOLD), ln(X(i), Y(0), X(i), Y(0) + 6), t(min(X(i), 412), Y(0) + 24, f'{i:,}'.replace(',', ' ') if i > 9999 else i, MUTED, 16)]
    b += [t(246, Y(0) + 48, 'число бросков (каждое деление — в 10 раз больше)', MUTED, 15), t(66, 18, 'частота орлов', GOLD, 16, anchor='start')]
    return fig(svg(446, 252, ''.join(b), maxw=446), 'Та же запись бросков, что в таблице. Сначала частота скачет, потом прижимается к половине.')


def v_rastvor():
    need('`(10 + 500) : 1010 ≈ 0,505`')
    b, x0, w = [], 14, 408
    for k, (n, s) in enumerate(((10, 'первые 10 бросков'), (110, 'ещё 100'), (1010, 'ещё 1000'))):
        y = 30 + k * 66
        new = (n - 10) // 2
        g0, g1 = w * 10 / n, w * new / n
        b += [t(x0, y - 8, ('после: ' if k else '') + s, MUTED, 16, anchor='start'), box(x0, y, g0, 30, GOLD, .8, 0)]
        if k:
            b += [box(x0 + g0, y, g1, 30, BLUE, .4, 1), box(x0 + g0 + g1, y, g1, 30, VIOLET, .3, 1),
                  t(x0 + g0 + g1 / 2, y + 21, f'{new} орлов', INK, 16), t(x0 + g0 + 1.5 * g1, y + 21, f'{new} решек', INK, 16)]
        else:
            b.append(t(x0 + w / 2, y + 21, '10 орлов', DARK, 17, weight=700))
        b.append(t(x0 + w, y - 8, f'частота {(10 + new) / n:.3f}'.rstrip('0').rstrip('.').replace('.', ','), GREEN, 16, anchor='end', weight=700))
    return fig(svg(436, 206, ''.join(b), maxw=436),
               'Каждая полоса — все броски сразу. Золотые 10 орлов на месте, но занимают всё меньшую долю. (Поровну в новых бросках — для примера.)')


FIGS = [
    ('Доля не бывает меньше 0 и больше 1.', v_shkala),
    ('У золотой монеты две равные возможности', v_monety),
    ('Двойка стоит в одной клетке, семёрка', v_summa),
    ('Случаев и правда три, но шансы у них разные.', v_dalamber),
    ('Проверим по таблице 36 исходов', v_hotya),
    ('P(хотя бы одна шестёрка) = 1 − 125/216 = 91/216', v_dopolnenie),
    ('P(разные) = 3/5 · 2/4 + 2/5 · 3/4 = 6/20 + 6/20 = 3/5', v_derevo),
    ('Второй тянет короткую с большей вероятностью', v_zhrebij),
    ('Всего коридоров 5, сыр в двух из них.', v_mysh),
    ('А плата за партию — 4 жетона.', v_srednee),
    ('В опросах б) и в) мы знаем о семье', v_semi),
    ('Первая догадка верна в одном случае из трёх.', v_monti),
    ('Коробка оказалась пустой, поэтому два исхода', v_zabyl),
    ('Частота подошла к 1/2.', v_chastota),
    ('Лишние орлы не возвращают', v_rastvor),
]

out, flat = {}, norm(MD)
for a, f in FIGS:
    assert flat.count(a) == 1, f'якорь встречается {flat.count(a)} раз: {a!r}'
    out[a] = f()
json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=1)
print('рисунков:', len(out))
