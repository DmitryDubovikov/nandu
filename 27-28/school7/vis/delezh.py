#!/usr/bin/env python3
"""Иллюстрации учебника «Справедливый делёж и голосование» (7 класс, пара 5) → math7_5_delezh_uchebnik.vis.json (целиком).

Числа на рисунках вычисляются здесь и сверяются через need с текстом MD.
В движении показаны возврат обрезка, остановка ножа, взносы в кассу и выплаты,
сравнение остатков и поочерёдное появление стрелок в круге большинства.

Запуск: python3 27-28/school7/vis/delezh.py
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, '26-27', 'school6', 'vis'))
import common
from common import (svg, fig, g, rect, line, dot, circle, arrow_defs_p,
                    GOLD, BLUE, GREEN, RED, VIOLET, GREY, INK, MUTED)

MDP = os.path.join(HERE, '..', 'math7_5_delezh_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math7_5_delezh_uchebnik.vis.json')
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


def arr(x1, y1, x2, y2, col, mid, sw=2):
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, f" marker-end='url(#{mid})'")


def tort(x, y, w, h, v, cols, size=18):
    """Торт из ломтиков с очками v; cols — цвет каждого ломтика."""
    return ''.join(box(x + i * w, y, w, h, cols[i], 0.25) + t(x + (i + .5) * w, y + h / 2 + 6, k, INK, size, weight=600)
                   for i, k in enumerate(v))


def nozh(x, y1, y2, col=RED):
    return line(round(x, 1), y1, round(x, 1), y2, col, 3.5, " stroke-dasharray='7 4'")


LISA, BARS = (1, 1, 1, 3, 3, 3), (2,) * 6
EZH, ZAY, KROT = (2, 2, 2, 2, 3, 1, 2, 2, 2), (3, 3, 3, 3, 1, 1, 1, 1, 2), (1, 4, 4, 4, 1, 1, 1, 1, 1)


# ——— глава 1 ———

def v_rezhet(cutter, cut, take):
    """Обе строки очков; разрез cut сделан поровну для режущего, выбирающий берёт часть take (0 — левая)."""
    b, x0, w = [], 84, 52
    for k, (name, v) in enumerate((('Лиса', LISA), ('Барсук', BARS))):
        y = 34 + 96 * k
        he = name != cutter                       # выбирающий
        mine = take if he else 1 - take
        cols = [GREEN if (i >= cut) == bool(mine) else GREY for i in range(6)]
        b += [t(76, y + 28, name, INK, 17, anchor='end', weight=600), tort(x0, y, w, 44, v, cols)]
        for part, (p, q) in enumerate(((0, cut), (cut, 6))):
            b.append(t(x0 + w * (p + q) / 2, y + 66, sum(v[p:q]), GREEN if part == mine else MUTED, 18, weight=700))
    b.append(nozh(x0 + w * cut, 18, 182))
    return svg(410, 206, ''.join(b), maxw=430)


def v_lisa():
    need('после ломтика 3, по 6 очков', 'Разрез идёт после ломтика 4')
    assert sum(LISA[3:]) == 9 and sum(BARS[:3]) == 6 and sum(LISA[:4]) == 6 and sum(BARS[:4]) == 8
    s = ("<div style='text-align:center;margin:2px 0'>Режет Барсук</div>" + v_rezhet('Барсук', 3, 1)
         + "<div style='text-align:center;margin:14px 0 2px'>Режет Лиса</div>" + v_rezhet('Лиса', 4, 0))
    return fig(s, 'В каждой строке свой счёт. Зелёным отмечен кусок, который достался хозяину строки. В строке того, кто режет, суммы равны.')


def v_polovina():
    need('Обе не могут быть меньше 6')
    b, x0, u = [], 40, 30
    for k, p in enumerate((3, 5, 6, 8)):
        y = 34 + 44 * k
        for a, w in ((0, p), (p, 12 - p)):
            best = w >= 6
            b += [box(x0 + a * u, y, w * u, 30, GREEN if best else GREY, 0.35 if best else 0.2),
                  t(x0 + (a + w / 2) * u, y + 21, w, GREEN if best else MUTED, 18, weight=700)]
    b += [line(x0 + 6 * u, 18, x0 + 6 * u, 206, GOLD, 2.5, " stroke-dasharray='5 4'"), t(x0 + 6 * u, 228, 'половина: 6', GOLD, 17)]
    return fig(svg(440, 240, ''.join(b), maxw=430), 'Здесь длина полоски показывает очки. Из двух частей хотя бы одна дотягивается до середины. При равенстве дотягиваются обе.')


def v_enot():
    need('на расстоянии `3/5` его ширины')
    v, x0, w = (3, 5, 2, 2), 30, 90
    assert sum(v) == 12 and v[0] + v[1] * 3 / 5 == sum(v) / 2
    b = [tort(x0, 30, w, 62, ('', '', '', ''), [BLUE, GOLD, BLUE, BLUE])]
    for i, k in enumerate(v):
        if i != 1:
            b.append(t(x0 + (i + .5) * w, 68, k, INK, 20, weight=600))
    for j in range(1, 5):
        b.append(line(x0 + w + j * w / 5, 30, x0 + w + j * w / 5, 92, GOLD, 1))
    for j in range(5):
        b.append(t(x0 + w + (j + .5) * w / 5, 67, 1, INK, 15))
    cx = x0 + w + 3 * w / 5
    b += [nozh(cx, 14, 108), t((x0 + cx) / 2, 130, '3 + 3 = 6', GREEN, 18, weight=700),
          t((cx + x0 + 4 * w) / 2, 130, '2 + 2 + 2 = 6', GREEN, 18, weight=700)]
    return fig(svg(420, 146, ''.join(b), maxw=430), 'Второй ломтик стоит 5 очков: пять полосок по одному очку, три из них идут налево.')


# ——— глава 2 ———

def v_naive():
    need('Крот выбирает первым и берёт часть 1–3')
    b, x0, w = [], 84, 38
    names = (('Ёж', EZH), ('Заяц', ZAY), ('Крот', KROT))
    who = {'Крот': 0, 'Заяц': 1, 'Ёж': 2}
    for k, (name, v) in enumerate(names):
        y = 22 + 60 * k
        parts = [sum(v[i:i + 3]) for i in (0, 3, 6)]
        b.append(t(76, y + 28, name, INK, 17, anchor='end', weight=600))
        for j, p in enumerate(parts):
            mine = who[name] == j
            col = (GREEN if p >= 6 else RED) if mine else GREY
            b += [box(x0 + j * 3 * w, y, 3 * w - 4, 42, col, 0.4 if mine else 0.12, 2 if mine else 1),
                  t(x0 + (j + .5) * 3 * w - 2, y + 28, p, col if mine else MUTED, 20, weight=700)]
    for j, s in enumerate(('1–3', '4–6', '7–9')):
        b.append(t(x0 + (j + .5) * 3 * w - 2, 218, s))
    return fig(svg(440, 230, ''.join(b), maxw=430), 'Цветное — что кому досталось. Зайцу не хватило до трети, до 6 очков.')


def v_obrezok():
    need('Ломтик 3 возвращается в пирог')
    x0, w, gap, b = 22, 38, 40, []
    y = 74
    # кусок (ломтики 1–2) слева, пирог (4–9) справа; ломтик 3 едет от куска к пирогу
    b.append(tort(x0, y, w, 56, ZAY[:2], [GREEN] * 2))
    b.append(tort(x0 + 3 * w + gap, y, w, 56, ZAY[3:], [BLUE] * 6))
    b.append(rect(x0 + 2 * w, y, w, 56, 'none', GREY, 1.5, 0, " stroke-dasharray='4 4'"))
    b.append(g('sl', 1.6, tort(x0 + 2 * w, y, w, 56, ZAY[2:3], [GOLD]), f";--to:translate({gap}px,0px)"))
    b += [g('fi', .6, nozh(x0 + 2 * w, y - 14, y + 70)),
          t(x0 + 1.5 * w, 30, 'до обрезки: 9', MUTED, 17),
          g('fi', 2.9, t(x0 + w, 166, '6 = треть', GREEN, 17, weight=700)),
          line(x0, 40, x0 + 3 * w, 40, MUTED, 1.5), line(x0, 40, x0, 50, MUTED, 1.5), line(x0 + 3 * w, 40, x0 + 3 * w, 50, MUTED, 1.5),
          g('fi', 2.9, t(x0 + 5.5 * w + gap, 166, 'остаток для Ежа и Крота', BLUE, 17))]
    return fig(svg(430, 182, ''.join(b), maxw=430),
               'Числа — очки Зайца. Он уменьшает кусок до своей трети. Третий ломтик возвращается в пирог, его снова можно делить.', fx=True)


def v_nozh():
    need('Заяц наберёт треть после ломтика 2, Ёж — после ломтика 3', 'четверть ломтика 3')
    x0, w, b = 24, 43, []
    b.append(tort(x0, 78, w, 46, range(1, 10), [GREEN] * 2 + [GREY] * 7, 16))
    marks = ((2, 'Заяц', GREEN, 62), (2.25, 'Крот', GOLD, 40), (3, 'Ёж', BLUE, 62))
    assert ZAY[0] + ZAY[1] == 6 and KROT[0] + KROT[1] + .25 * KROT[2] == 6 and sum(EZH[:3]) == 6
    for m, name, col, y in marks:
        x = x0 + m * w
        b.append(line(round(x, 1), y + 4, round(x, 1), 134, col, 3))
        b.append(t(x - 4 if name == 'Заяц' else x, y - 4, name, col, 17, anchor='end' if name == 'Заяц' else 'start', weight=700))
    knife = nozh(x0, 68, 150, RED) + t(x0, 168, '▲', RED, 17)
    b += [g('sl', .8, knife, f';--to:translate({2*w}px,0px)'),
          g('fi', 2.1, t(x0+2*w+16, 164, 'Стоп!', GREEN, 18, anchor='start', weight=700))]
    return fig(svg(432, 182, ''.join(b), maxw=430), 'Цифры на пироге — номера ломтиков. Цветные отметки показывают, где у каждого наберётся треть. До отметки Крота нож уже не дойдёт.', fx=True)


def v_zavist():
    need('кусок Крота он ценит в 7')
    b, x0, w = [], 24, 43
    b.append(tort(x0, 40, w, 50, ZAY, [GREEN] * 2 + [GOLD] * 3 + [BLUE] * 4))
    for p, q, name, col in ((0, 2, 'у Зайца', GREEN), (2, 5, 'у Крота', GOLD), (5, 9, 'у Ежа', BLUE)):
        m = x0 + w * (p + q) / 2
        b += [t(m, 28, name, col, 17), t(m, 118, sum(ZAY[p:q]), col, 24, weight=700)]
    return fig(svg(432, 130, ''.join(b), maxw=430), 'Весь пирог глазами Зайца: 6 очков — его треть, но у соседа 7.')


# ——— глава 3 ———

def kassa(put, take, name1, name2):
    b = [arrow_defs_p('dl3k', [RED, GREEN])]
    b += [box(8, 42, 104, 62, BLUE, 0.2, 2, 8), t(60, 68, name1, INK, 18, weight=700), t(60, 92, 'телескоп', BLUE, 16),
          box(170, 30, 100, 86, GOLD, 0.15, 2, 8), t(220, 56, 'касса', GOLD, 18, weight=700),
          box(328, 42, 104, 62, VIOLET, 0.2, 2, 8), t(380, 79, name2, INK, 18, weight=700)]
    b += [g('fi', .3, arr(112, 60, 166, 60, RED, 'dl3k0') + t(140, 50, put, RED, 18, weight=700)),
          g('fi', 1.2, arr(270, 60, 324, 60, GREEN, 'dl3k1') + t(297, 50, take, GREEN, 18, weight=700)),
          g('fi', 2.1, t(220, 84, f'{put} − {take}', INK, 18) + t(220, 106, f'= {put - take}', INK, 18))]
    r = (put - take) // 2
    b += [g('fi', 3, arr(170, 92, 116, 92, GREEN, 'dl3k1') + t(142, 114, f'+{r}', GREEN, 18, weight=700)
                 + arr(270, 92, 324, 92, GREEN, 'dl3k1') + t(297, 114, f'+{r}', GREEN, 18, weight=700)),
          g('fi', 3.9, t(88, 148, f'платит {put-r}', BLUE, 17, weight=600) + t(353, 148, f'получает {take+r}', VIOLET, 17, weight=600))]
    return svg(440, 162, ''.join(b), maxw=440)


def v_kassa():
    need('`50 − 30 = 20` монет', 'остаток поделить поровну, по 10')
    return fig(kassa(50, 30, 'Боря', 'Аня'), 'Верхние стрелки показывают первый расчёт. По нижним каждому возвращается половина остатка.', fx=True)


def v_troe():
    need('| 110 | 80 |', '| 120 | 90 |', '| 70 | 40 |')
    b, x0, u = [], 76, 2.5
    for k, (name, share) in enumerate((('Вера', 80), ('Глеб', 90), ('Даша', 40))):
        y = 14 + 50 * k
        b += [t(66, y + 23, name, INK, 17, anchor='end', weight=600), box(x0, y, share * u, 34, BLUE, 0.35),
              box(x0 + share * u, y, 30 * u, 34, GREEN, 0.35), t(x0 + share * u / 2, y + 23, share, INK, 18, weight=700),
              t(x0 + (share + 15) * u, y + 23, '+30', GREEN, 18, weight=700)]
    b += [dot(84, 180, 7, BLUE), t(98, 186, 'своя доля', BLUE, 17, anchor='start'), dot(210, 180, 7, GREEN), t(224, 186, 'треть остатка', GREEN, 17, anchor='start')]
    return fig(svg(420, 200, ''.join(b), maxw=420), 'Доли разные, потому что ставки разные, а прибавка у всех одна.')


def v_srednee():
    need('`50 + 40 + 20 = 110`')
    b, bids, x0, u = [], (('Вера', 150), ('Глеб', 120), ('Даша', 60)), 76, 2
    for k, (name, v) in enumerate(bids):
        y = 14 + 44 * k
        col = GOLD if k == 0 else GREY
        b += [t(66, y + 21, name, INK, 17, anchor='end'), box(x0, y, v * u, 30, col, 0.3), t(x0 + v * u + 8, y + 21, v, INK, 17, anchor='start', weight=700)]
    m = sum(v for _, v in bids) / 3
    assert m == 110
    b += [line(x0 + m * u, 6, x0 + m * u, 146, BLUE, 2.5, " stroke-dasharray='6 4'"), t(x0 + m * u, 168, 'среднее 110', BLUE, 17, weight=700)]
    return fig(svg(420, 180, ''.join(b), maxw=420), 'Ставки на велосипед. Самая длинная полоска доходит как минимум до среднего. Если все ставки равны, каждая закончится точно на синей черте.')


# ——— глава 4 ———

def v_kvoty():
    need('| квота | 4,4 | 3,3 | 2,3 | 10 |')
    b, x0, u = [], 66, 62
    for k, (n, q) in enumerate(((44, 44), (33, 33), (23, 23))):
        y = 12 + 54 * k
        whole, part = q // 10, q % 10
        b.append(t(54, y + 27, n, INK, 19, anchor='end', weight=700))
        for i in range(whole):
            b.append(box(x0 + i * u, y, u - 5, 38, BLUE, 0.35))
        b += [box(x0 + whole * u, y, (u - 5) * part / 10, 38, GOLD if k == 0 else GREY, 0.6),
              rect(x0 + whole * u, y, u - 5, 38, 'none', GOLD if k == 0 else GREY, 1.5, 0, " stroke-dasharray='4 4'"),
              t(x0 + (whole + 1) * u + 4, y + 25, f'0,{part}', GOLD if k == 0 else MUTED, 17, anchor='start', weight=700)]
    b.append(t(66, 190, '9 мест роздано, десятое — золотое', GOLD, 16, anchor='start'))
    return fig(svg(430, 202, ''.join(b), maxw=430), 'Слева — число ребят в отряде. В пунктирной рамке видна дробная часть квоты. Отряду из 44 человек не хватает до квоты больше всего.')


def v_ostatki():
    p = (13, 9, 2)
    r6, r7 = [x * 6 % 24 for x in p], [x * 7 % 24 for x in p]
    assert r6 == [6, 6, 12] and r7 == [19, 15, 14]
    need('| 13 пиратов | 6 | 13 | 19 |', '| 9 пиратов | 6 | 9 | 15 |', '| 2 пирата | 12 | 2 | 14 |')
    b, x0, u = [], 120, 13
    for k, (n, s) in enumerate(zip(p, ('13 пиратов', '9 пиратов', '2 пирата'))):
        y = 14 + 52 * k
        b += [t(110, y + 24, s, INK, 17, anchor='end'), box(x0, y, r6[k] * u, 36, GOLD if k == 2 else GREY, 0.4),
              t(x0 + r6[k] * u / 2, y + 24, r6[k], INK, 18, weight=700),
              g('fi', .8 + k * .6, box(x0 + r6[k] * u, y, n * u, 36, BLUE, 0.35)
                + t(x0 + (r6[k] + n / 2) * u, y + 24, f'+{n}', BLUE, 16, weight=700)),
              g('fi', 2.8, t(x0 + r7[k] * u + 10, y + 25, r7[k], GREEN if k < 2 else RED, 19, anchor='start', weight=700))]
    b += [t(220, 184, 'При 6 трубах впереди два пирата.', GOLD, 16),
          g('fi', 3.3, t(220, 209, 'При 7 трубах их обогнали оба экипажа.', MUTED, 16))]
    return fig(svg(440, 222, ''.join(b), maxw=440), 'Синим показано, на сколько вырос каждый остаток. На этот раз ни у кого не набралось полных 24.', fx=True)




# ——— глава 5 ———

COL = {'каток': BLUE, 'кино': VIOLET, 'зоопарк': GREEN}
BUL = [('каток', 'зоопарк', 'кино')] * 4 + [('кино', 'зоопарк', 'каток')] * 3 + [('зоопарк', 'кино', 'каток')] * 2


def v_bull():
    need('| 4 | каток | зоопарк | кино |', '| 3 | кино | зоопарк | каток |', '| 2 | зоопарк | кино | каток |')
    b, x0, w = [], 56, 40
    for r in range(3):
        b.append(t(46, 36 + 42 * r + 6, f'{r + 1}-е', MUTED, 16, anchor='end'))
        for i, v in enumerate(BUL):
            x = x0 + i * w + (i >= 4) * 8 + (i >= 7) * 8
            b.append(box(x, 14 + 42 * r, w - 5, 36, COL[v[r]], 0.5, 1, 4))
    for k, (s, col) in enumerate(COL.items()):
        b += [box(56 + 120 * k, 152, 16, 16, col, 0.5, 1, 3), t(80 + 120 * k, 166, s, col, 17, anchor='start', weight=600)]
    return fig(svg(440, 180, ''.join(b), maxw=440), 'Столбик — один бюллетень. Синий чаще всех наверху, но ещё чаще внизу. Зелёного внизу нет совсем.')


def v_podschet():
    need('`4 · 2 = 8`', '`3 · 2 + 2 · 1 = 8`', '`2 · 2 + 4 · 1 + 3 · 1 = 11`')
    b = []
    first = {c: sum(v[0] == c for v in BUL) for c in COL}
    second = {c: sum(min(v.index('каток'), v.index('кино')) == v.index(c) for v in BUL) for c in ('каток', 'кино')}
    bord = {c: sum(2 - v.index(c) for v in BUL) for c in COL}
    assert first == {'каток': 4, 'кино': 3, 'зоопарк': 2} and second == {'каток': 4, 'кино': 5} and bord == {'каток': 8, 'кино': 8, 'зоопарк': 11}
    for k, (name, d) in enumerate((('первые места', first), ('второй тур', second), ('баллы Борда', bord))):
        x = 10 + 145 * k
        m = max(d.values())
        b.append(t(x + 62, 186, name, INK, 17))
        for j, c in enumerate(COL):
            if c not in d:
                b.append(t(x + 20 + 42 * j, 156, '—', MUTED, 18))
                continue
            h = d[c] * 116 / m
            win = d[c] == m
            b += [box(x + 2 + 42 * j, 160 - h, 36, h, COL[c], 0.65 if win else 0.2, 2.5 if win else 1),
                  t(x + 20 + 42 * j, 152 - h, d[c], COL[c], 18, weight=700)]
    return fig(svg(440, 200, ''.join(b), maxw=440), 'Каток синий, кино фиолетовое, зоопарк зелёный. Самый высокий столбик каждый раз другого цвета.')


# ——— глава 6 ———

def v_krug():
    need('лапта и прятки: за лапту Тим и Юра', 'прятки и шашки: за прятки Тим и Ника', 'шашки и лапта: за шашки Ника и Юра')
    P = {'лапта': (220, 42), 'прятки': (360, 200), 'шашки': (80, 200)}
    b = [arrow_defs_p('dl6k', [GOLD])]
    delay = .4
    for p, q, s, (lx, ly), an in (('лапта', 'прятки', 'Тим и Юра', (308, 112), 'start'), ('прятки', 'шашки', 'Тим и Ника', (220, 226), 'middle'),
                                  ('шашки', 'лапта', 'Ника и Юра', (132, 112), 'end')):
        (x1, y1), (x2, y2) = P[p], P[q]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        r1, r2 = (62, 62) if y1 == y2 else (36, 40)
        b.append(g('fi', delay, arr(x1 + ux * r1, y1 + uy * r1, x2 - ux * r2, y2 - uy * r2, GOLD, 'dl6k0', 3)
                   + t(lx, ly, s, GOLD, 17, anchor=an)))
        delay += 1.2
    for s, (x, y) in P.items():
        b += [box(x - 48, y - 22, 96, 40, BLUE, 0.2, 2, 10), t(x, y + 5, s, INK, 19, weight=700)]
    return fig(svg(440, 240, ''.join(b), maxw=420), 'Стрелка идёт от победителя к побеждённому. Прочитай имена возле каждой стрелки. Большинство всякий раз другое.', fx=True)


def v_poryadok():
    need('| лапта и прятки | лапта | шашек | шашки |', '| прятки и шашки | прятки | лапты | лапта |', '| шашки и лапта | шашки | пряток | прятки |')
    b = [arrow_defs_p('dl6p', [MUTED])]
    for k, (p, q, r) in enumerate((('лапта', 'прятки', 'шашки'), ('прятки', 'шашки', 'лапта'), ('шашки', 'лапта', 'прятки'))):
        y = 14 + 84 * k
        b += [t(76, y + 18, p, INK, 18, anchor='end', weight=700), t(76, y + 50, q, GREY, 18, anchor='end'),
              arr(84, y + 13, 122, y + 25, MUTED, 'dl6p0'), arr(84, y + 45, 122, y + 33, MUTED, 'dl6p0'),
              t(166, y + 35, p, INK, 18, weight=700), t(246, y + 58, r, GOLD, 18, anchor='end', weight=700),
              arr(208, y + 29, 284, y + 29, MUTED, 'dl6p0'), arr(254, y + 53, 288, y + 37, MUTED, 'dl6p0'),
              box(294, y + 10, 104, 38, GREEN, 0.25, 2, 8), t(346, y + 35, r, GREEN, 19, weight=700)]
        if k < 2:
            b.append(line(10, y + 72, 410, y + 72, '#26303d', 1))
    return fig(svg(420, 260, ''.join(b), maxw=420), 'Золотая игра вступает последней и встречает как раз ту, которую бьёт.')


FIGS = {
    'никто не получил меньше половины. Это не удача': v_lisa,
    'Тот, кто выбирает. Для него две части вместе': v_polovina,
    'от второго ломтика осталось 2 очка': v_enot,
    'Крот выбирает первым и берёт часть 1–3': v_naive,
    'Ломтик 3 возвращается в пирог': v_obrezok,
    'Заяц наберёт треть после ломтика 2': v_nozh,
    'У Зайца законная треть, 6 очков': v_zavist,
    'Договоримся и остаток поделить поровну': v_kassa,
    'столько же получила Даша': v_troe,
    'Самое большое число не меньше среднего': v_srednee,
    'Почему хватит по одной добавке': v_kvoty,
    'У маленького экипажа остаток тоже вырос': v_ostatki,
    'Казалось бы, осталось посчитать': v_bull,
    'Пока не выбрано правило, у вопроса': v_podschet,
    'Это парадокс Кондорсе': v_krug,
    'Победителя первой пары бьёт не тот': v_poryadok,
}


if __name__ == '__main__':
    import importlib.util
    spec = importlib.util.spec_from_file_location('m2h', os.path.join(ROOT, 'tools', 'md2html.py'))
    m2h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ['x']
    spec.loader.exec_module(m2h)
    sys.argv = argv
    _, _, chapters, _ = m2h.split_chapters(MD)
    blocks = [norm(v) for c in chapters for _, v in c['blocks']]
    out = {}
    for anchor, f in FIGS.items():
        hits = [b for b in blocks if anchor in b]
        assert len(hits) == 1, f'якорь «{anchor}» встречается в {len(hits)} блоках'
        out[anchor] = f()
    from opyty7 import dobavit
    dobavit(out, MD, 'delezh')
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(FIGS), 'рисунков,', len(out)-len(FIGS), 'опытов,', sum('class="fx' in v for v in out.values()), 'анимаций →', os.path.relpath(VIS))
