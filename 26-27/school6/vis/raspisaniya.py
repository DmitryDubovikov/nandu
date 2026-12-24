#!/usr/bin/env python3
"""Иллюстрации учебника «Теория расписаний» (6 класс, пара 8) → math6_8_raspisaniya_uchebnik.vis.json (пишется целиком).

Центральный рисунок — полоски работ на шкале времени (диаграмма Гантта). Длины и моменты вычисляются здесь.
Движение — только обмен соседей (гл. 2 и 3) и замена первого фильма (гл. 4).

Запуск: python3 26-27/school6/vis/raspisaniya.py
"""
import json, os, re

import common
from common import (svg, fig, g, rect, line, circle, arrow_defs_p,
                    GOLD, BLUE, GREEN, RED, VIOLET, CYAN, GREY, INK, MUTED, DARK)

HERE = os.path.dirname(os.path.abspath(__file__))
MDP = os.path.join(HERE, '..', 'math6_8_raspisaniya_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math6_8_raspisaniya_uchebnik.vis.json')
MD = open(MDP).read()


def t(x, y, s, fill=MUTED, size=16, *a, **k):
    return common.t(round(x, 1), round(y, 1), s, fill, max(size, 15), *a, **k)


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()


def need(*ss):
    for s in ss:
        assert s in MD, f'нет в MD: {s!r}'


def bar(x, y, w, h, col, s='', size=16, op=0.4, fill=INK):
    """Полоска работы: длина — время, подпись внутри."""
    b = rect(round(x + 1, 1), y, round(w - 2, 1), h, col, col, 1.5, 4, extra=f" fill-opacity='{op}'")
    return b + (t(x + w / 2, y + h / 2 + 6, s, fill, size) if s != '' else '')


def axis(x0, y, u, marks, top=None, unit=''):
    """Шкала времени: подписи marks под осью; top — до какой высоты тянуть тонкие линии вверх."""
    b = line(x0, y, round(x0 + max(marks) * u + 8, 1), y, MUTED, 1.5)
    for m in marks:
        x = round(x0 + m * u, 1)
        b += line(x, y - (y - top if top is not None else 5), x, y + 5, MUTED, 1, " stroke-opacity='0.35'" if top is not None else '')
        b += t(x, y + 22, m, MUTED, 15)
    return b + (t(x0 + max(marks) * u, y + 42, unit, MUTED, 15, anchor='end') if unit else '')


def ends(ds):
    m, out = 0, []
    for d in ds:
        m += d
        out.append(m)
    return out


# ——— вступление ———

def v_chaynik():
    need('уйдёт 8 минут', 'всего 5')
    u, x0, b = 44, 60, ''
    b += t(x0, 20, 'по очереди', MUTED, 16, anchor='start')
    b += bar(x0, 30, 5 * u, 32, BLUE, 'чайник') + bar(x0 + 5 * u, 30, 3 * u, 32, GOLD, 'бутерброд')
    b += t(x0, 96, 'одновременно', MUTED, 16, anchor='start')
    b += bar(x0, 106, 5 * u, 32, BLUE, 'чайник') + bar(x0, 142, 3 * u, 32, GOLD, 'бутерброд')
    b += axis(x0, 186, u, [0, 3, 5, 8], unit='минуты')
    b += line(x0 + 8 * u, 26, x0 + 8 * u, 186, RED, 1.5, " stroke-dasharray='5 4'") + line(x0 + 5 * u, 102, x0 + 5 * u, 186, GREEN, 2, " stroke-dasharray='5 4'")
    return fig(svg(456, 232, b, maxw=456), 'Три минуты на бутерброд укладываются в пять минут, за которые закипит вода.')


# ——— глава 1 ———

JOBS = {'замес': (5, []), 'отдых': (15, ['замес']), 'блины': (12, ['отдых']), 'чистка': (8, []), 'тушение': (14, ['чистка']),
        'завернуть': (4, ['блины', 'тушение']), 'чай': (7, [])}


def early():
    st, en = {}, {}
    while len(en) < len(JOBS):
        for j, (d, pre) in JOBS.items():
            if j not in en and all(p in en for p in pre):
                st[j] = max([en[p] for p in pre], default=0)
                en[j] = st[j] + d
    return st, en


def v_strelki():
    need('замес → отдых → блины → завернуть', 'чистка → тушение → завернуть')
    P = {'замес': (52, 44), 'отдых': (160, 44), 'блины': (268, 44), 'завернуть': (396, 84), 'чистка': (106, 124), 'тушение': (214, 124), 'чай': (52, 190)}
    crit = ('замес', 'отдых', 'блины', 'завернуть')
    b, W = arrow_defs_p('rs1a', [GOLD, MUTED]), 84
    for j, (d, pre) in JOBS.items():
        x, y = P[j]
        for p in pre:
            c = p in crit
            px, py = P[p]
            b += line(px + W / 2 + 2, py, x - (W / 2 if j != 'завернуть' else 48) - 2, y + (0 if y == py else -8 if py < y else 8), GOLD if c else MUTED, 2.5 if c else 1.8,
                      f" marker-end='url(#rs1a{0 if c else 1})'")
    for j, (x, y) in P.items():
        c, w = j in crit, 96 if j == 'завернуть' else W
        b += rect(x - w / 2, y - 24, w, 48, GOLD if c else GREY, GOLD if c else MUTED, 2 if c else 1.5, 8, extra=" fill-opacity='0.2'")
        b += t(x, y - 3, j, INK, 15) + t(x, y + 17, JOBS[j][0], GOLD if c else MUTED, 16, weight=700)
    return fig(svg(456, 222, b, maxw=456), 'В каждой рамке указана длительность в минутах. Заваривать чай можно независимо от остальных дел. Но к завтраку и чай должен быть готов.')


def v_zavtrak():
    st, en = early()
    assert max(en.values()) == 36
    u, x0, b = 10.4, 62, ''
    rows = [('тесто', ['замес', 'отдых', 'блины', 'завернуть']), ('яблоки', ['чистка', 'тушение']), ('чай', ['чай'])]
    b += axis(x0, 158, u, [0, 5, 8, 20, 22, 32, 36], top=20, unit='минуты')
    for k, (nm, js) in enumerate(rows):
        y = 26 + 44 * k
        b += t(x0 - 8, y + 22, nm, MUTED, 15, anchor='end')
        for j in js:
            b += bar(x0 + st[j] * u, y, JOBS[j][0] * u, 34, (GOLD, VIOLET, BLUE)[k], {'завернуть': ''}.get(j, j if j != 'чай' else ''), 15)
    b += t(x0 + 27 * u, 26 + 44 + 22, 'ждут блинов', MUTED, 15)
    b += t(x0 + 34 * u, 16, 'завернуть', GOLD, 15, anchor='middle')
    return fig(svg(456, 206, b, maxw=456), 'Золотые полоски стоят вплотную от нуля до конца. У яблок и чая есть запас, поэтому они ничего не задерживают.')


def v_odin():
    need('За первые 5 минут повар замесит тесто', 'С 5-й до 13-й минуты', 'С 13-й до 20-й',
         'с 20-й до 32-й минуты', 'к 27-й минуте', 'с 32-й до 36-й')
    u, x0 = 10.4, 62
    b = axis(x0, 116, u, [0, 5, 13, 20, 27, 32, 36], top=20, unit='минуты')
    for a, z, s, c in ((0, 5, 'замес', GOLD), (5, 13, 'чистка', VIOLET), (13, 20, 'чай', BLUE), (20, 32, 'блины', GOLD), (32, 36, '', GOLD)):
        b += bar(x0 + a * u, 26, (z - a) * u, 34, c, s, 15)
    b += t(x0 + 34 * u, 16, 'завернуть', GOLD, 15)
    b += t(x0 - 8, 48, 'повар', MUTED, 15, anchor='end') + t(x0 - 8, 86, 'само', MUTED, 15, anchor='end')
    b += bar(x0 + 5 * u, 66, 15 * u, 20, GOLD, 'отдых', 15, 0.15)
    b += bar(x0 + 13 * u, 90, 14 * u, 20, VIOLET, 'тушение', 15, 0.15)
    return fig(svg(456, 164, b, maxw=456), 'Верхняя строка заполнена без единой щели: повар занят все 36 минут.')


# ——— глава 2 ———

ORD = {1: ('тост', GREEN), 3: ('яичница', GOLD), 10: ('рыба', BLUE)}


def v_dva_poryadka():
    need('| 1, 3, 10 | 1, 4, 14 | 19 |', '| 10, 3, 1 | 10, 13, 14 | 37 |')
    u, x0, b = 21, 78, ''
    for m, p in enumerate(((10, 3, 1), (1, 3, 10))):
        y0 = 20 + 152 * m
        s = 0
        for k, (d, e) in enumerate(zip(p, ends(p))):
            nm, c = ORD[d]
            y = y0 + 32 * k
            s += e
            if e > d:
                b += bar(x0, y, (e - d) * u, 26, GREY, 'очередь' if (e-d)*u >= 75 else '', 15, 0.2, MUTED)
            b += bar(x0 + (e - d) * u, y, d * u, 26, c) + t(x0 - 8, y + 19, nm, c, 15, anchor='end') + t(x0 + e * u + 8, y + 19, e, INK, 16, anchor='start', weight=700)
        b += line(x0, y0 + 98, x0 + 14 * u, y0 + 98, MUTED, 1.5)
        b += t(x0, y0 + 120, f'сумма ожиданий {s}', (RED, GREEN)[m], 17, anchor='start', weight=700)
    return fig(svg(430, 302, b, maxw=440), 'Серым показано время в очереди, цветом — приготовление блюда. Гость ждёт всё это время до самого конца полоски.')


def swap(x0, u, y, h, first, a, b_):
    """Длинная полоска сдвигается вбок, короткая обходит её сверху."""
    (da, sa, ca), (db, sb, cb) = a, b_
    delta = h + 7
    parts = []
    for duration, name, color, start, dx in ((da, sa, ca, first, db), (db, sb, cb, first+da, -da)):
        item = bar(x0 + start*u, y, duration*u, h, color, name)
        short = duration == min(da, db)
        if short:
            item = g('sl', 0.4, item, f';--to:translate(0px,{-delta}px)')
        item = g('sl', 1.6, item, f';--to:translate({dx*u}px,0px)')
        if short:
            item = g('sl', 2.8, item, f';--to:translate(0px,{delta}px)')
        parts.append(item)
    return ''.join(parts)


def v_obmen():
    need('| было: 1, 10, 3 | 1 | 11 | 14 | 26 |', '| стало: 1, 3, 10 | 1 | 14 | 4 | 19 |')
    u, x0 = 28, 26
    b = t(x0, 18, 'было', MUTED, 16, anchor='start') + bar(x0, 26, u, 34, GREEN) + bar(x0 + u, 26, 10 * u, 34, BLUE, 'рыба') + bar(x0 + 11 * u, 26, 3 * u, 34, GOLD, 'яичница')
    b += axis(x0, 66, u, [0, 1, 11, 14])
    b += t(x0, 118, 'стало', MUTED, 16, anchor='start') + bar(x0, 172, u, 34, GREEN)
    b += swap(x0, u, 172, 34, 1, (10, 'рыба', BLUE), (3, 'яичница', GOLD))
    b += axis(x0, 212, u, [0, 14]) + g('fi', 4.0, t(x0 + 4 * u, 234, 4, GOLD, 16, weight=700) + t(x0 + u, 234, 1, MUTED, 15)
                                       + t(x0 + 4 * u, 258, 'на 10 раньше', GOLD, 16) + t(x0 + 14 * u, 258, 'на 3 позже', BLUE, 16, anchor='end'))
    return fig(svg(440, 270, b, maxw=440), 'Зелёная полоска — тост. Рыба и яичница вместе занимают одни и те же 13 минут. Зато один гость выиграл 10 минут, а другой потерял всего 3.', fx=True)


# ——— глава 3 ———

SEW = {'шляпа': (1, 10, GREEN), 'плащ': (4, 5, VIOLET), 'костюм дракона': (6, 8, BLUE)}


def deadline_mark(x, y, h, color):
    # Пунктир над и под строкой оставляет подпись читаемой во время обмена.
    return ''.join(line(x, a, x, b, color, 2.4, " stroke-dasharray='5 3'")
                   for a, b in ((y - 8, y + 7), (y + h - 6, y + h + 6)))


def v_sroki():
    u, x0, b = 34, 34, ''
    for m, p in enumerate((('шляпа', 'плащ', 'костюм дракона'), ('плащ', 'костюм дракона', 'шляпа'))):
        y = 58 + 150 * m
        b += t(x0, y - 38, ('сначала короткие', 'по срокам')[m], MUTED, 16, anchor='start')
        E = ends([SEW[k][0] for k in p])
        worst = 0
        for k, e in zip(p, E):
            d, s, c = SEW[k]
            b += bar(x0 + (e - d) * u, y, d * u, 36, c, k if d > 1 else 'ш')
            b += deadline_mark(x0 + s * u, y, 36, c) + t(x0 + s * u, y - 13, f'срок {s}', c, 15)
            worst = max(worst, e - s)
            if e > s:
                yy = y + 48 + (0 if k == 'костюм дракона' else 9)
                b += line(x0 + s * u, yy, x0 + e * u, yy, RED, 4)
        b += t(x0, y + 72, f'самое большое опоздание — {worst}', (RED, GREEN)[m], 16, anchor='start', weight=700)
        assert worst == (3, 2)[m]
    return fig(svg(438, 290, b, maxw=440), 'Пунктир отмечает срок заказа того же цвета, красная черта — опоздание. Буквой «ш» обозначена шляпа.')


def v_obmen_sroki():
    need('готова на 11-й, опоздание 1', 'готов на 10-й, опоздание 2')
    u, x0, b = 34, 34, ''
    for k, y in (('было', 43), ('стало', 207)):
        b += t(x0, y - 14, k, MUTED, 16, anchor='start') + bar(x0, y, 4 * u, 34, VIOLET, 'плащ')
        for s, c in ((8, BLUE), (10, GREEN)):
            b += deadline_mark(x0 + s * u, y, 34, c)
            b += t(x0 + s * u, y - (13 if k == 'было' else 55), f'срок {s}', c, 15)
    b += bar(x0 + 4 * u, 43, u, 34, GREEN, 'ш') + bar(x0 + 5 * u, 43, 6 * u, 34, BLUE, 'костюм дракона')
    b += line(x0 + 8 * u, 91, x0 + 11 * u, 91, RED, 4) + t(x0 + 9.5 * u, 111, 'опоздание 3', RED, 15)
    b += swap(x0, u, 207, 34, 4, (1, 'ш', GREEN), (6, 'костюм дракона', BLUE))
    b += g('fi', 4.0, line(x0 + 8 * u, 253, x0 + 10 * u, 253, BLUE, 4) + line(x0 + 10 * u, 262, x0 + 11 * u, 262, GREEN, 4)
           + t(x0 + 10 * u, 286, 'опоздание 2', BLUE, 15, anchor='end') + t(x0 + 11 * u, 286, 'и 1', GREEN, 15, anchor='end'))
    return fig(svg(438, 298, b, maxw=440), 'Костюм дракона и шляпу шьют в другом порядке. Сроки остались прежними, и оба заказа по-прежнему готовы к концу 11-го дня.', fx=True)


def sroki(order):
    """День сдачи и опоздание каждого заказа при пошиве без перерывов."""
    end, result = 0, {}
    for item in order:
        duration, due, _ = SEW[item]
        end += duration
        result[item] = (end, max(0, end - due))
    return result


def v_sravnenie():
    """Что осталось от трёх дней опоздания после обмена двух заказов."""
    before = sroki(('плащ', 'шляпа', 'костюм дракона'))
    after = sroki(('плащ', 'костюм дракона', 'шляпа'))
    rows = [(before, 'костюм дракона'), (after, 'костюм дракона'), (after, 'шляпа')]
    assert [r[k][1] for r, k in rows] == [3, 2, 1]
    need('костюм дракона опаздывал на 3 дня', 'она опоздала всего на день')
    def x(day):
        return 163 + 65 * (day - 8)
    b = t(7, 19, 'ДО ОБМЕНА', MUTED, 15, anchor='start')
    b += t(7, 104, 'ПОСЛЕ ОБМЕНА', MUTED, 15, anchor='start')
    b += t(410, 19, 'всего', MUTED, 15)
    for day in range(8, 12):
        b += t(x(day), 19, day, INK, 16)
        b += line(x(day), 26, x(day), 195, MUTED, 1, " stroke-opacity='0.6' stroke-dasharray='3 4'")
    for i, (schedule, key) in enumerate(rows):
        y = (50, 130, 174)[i]
        due, color = SEW[key][1:]
        end, late = schedule[key]
        b += t(7, y+5, key, color, 16, anchor='start')
        for d in range(due, end):
            b += rect(x(d)+2, y-12, 61, 24, RED, RED, 1.5, 4, extra=" fill-opacity='0.32'")
        unit = 'день' if late == 1 else 'дня'
        b += t(410, y+6, f'{late} {unit}', INK, 17, weight=700)
    b += line(7, 78, 449, 78, GREY, 1.3)
    return fig(svg(456, 200, b, maxw=456),
               'Каждая клетка — день после срока сдачи. У костюма дракона убрали один день справа. Для шляпы отсчёт начался на два дня позже. Сравни каждую нижнюю полоску с верхней.')


def v_poryadok():
    """Отмечаем все перепутанные пары, меняем только соседей."""
    order = ['шляпа', 'костюм дракона', 'плащ']
    need('10, 8, 5', '10, 5, 8', 'Остались две перепутанные пары')
    centers = [41, 121, 201]
    b = ''
    for name, x in [('плащ', 60), ('костюм дракона', 226), ('шляпа', 399)]:
        _, deadline, color = SEW[name]
        b += t(x, 18, f'{deadline} — {name}', color, 16)
    b += line(7, 32, 449, 32, GREY, 1.3)
    b += t(121, 61, 'Сроки по порядку шитья', MUTED, 16)
    for x, a, z in [(290, 'Перепутано', 'пар'), (404, 'Наибольшее', 'опоздание')]:
        b += t(x, 52, a, MUTED, 15) + t(x, 70, z, MUTED, 15)
    for i, swap_at in enumerate([1, 0, 1, None]):
        y = 97 + i*69
        days = [SEW[k][1] for k in order]
        count = sum(left > right for j, left in enumerate(days) for right in days[j+1:])
        worst = max(late for _, late in sroki(order).values())
        assert count == 3-i and worst == (6, 3, 3, 2)[i]
        b += t(290, y+6, count, GREEN if not count else GOLD, 19, weight=700)
        b += t(404, y+6, f'{worst} ' + ('дней' if worst == 6 else 'дня'), INK, 17)
        for j, name in enumerate(order):
            x = centers[j]
            _, day, color = SEW[name]
            b += rect(x-31, y-16, 62, 32, color, color, 1.5, 6, extra=" fill-opacity='0.18'")
            b += t(x, y+6, day, INK, 18, weight=700)
        if swap_at is None:
            break
        j = swap_at
        assert days[j] > days[j+1]
        for src, dest in ((j, j+1), (j+1, j)):
            if src > dest:
                b += line(centers[src], y+17, centers[dest], y+52, DARK, 7)
            b += line(centers[src], y+17, centers[dest], y+52, SEW[order[src]][2], 2.8)
        order[j], order[j+1] = order[j+1], order[j]
    return fig(svg(456, 330, b, maxw=456),
               'Читай сверху вниз. Цветные линии показывают, какие два заказа поменялись местами. В первой строке плащ готов лишь на 11-й день вместо 5-го. Отсюда 6 дней опоздания.')


# ——— глава 4 ———

FILMS = [('Сага', 10, 18), ('Кот-сыщик', 11, 14), ('Муха', 13, 15), ('Пираты', 14, 17), ('Робот', 16, 19), ('Пельмень', 17, 20)]


def kino(x0, u, y, films, cols, h=26):
    b = ''
    for k, (nm, a, z) in enumerate(films):
        b += bar(x0 + (a - 10) * u, y + (h + 6) * k, (z - a) * u, h, cols.get(nm, GREY), nm, 15, 0.4 if nm in cols else 0.18, INK if nm in cols else MUTED)
    return b


def hours(x0, u, y, top, hs):
    b = ''
    for h in hs:
        x = x0 + (h - 10) * u
        b += line(x, top, x, y, MUTED, 1, " stroke-opacity='0.35'") + t(x, y + 18, h, MUTED, 15)
    return b


def v_filmy():
    for nm, a, z in FILMS:
        need(f'с {a} до {z}')
    x0, u = 24, 40
    b = hours(x0, u, 208, 8, range(10, 21)) + kino(x0, u, 12, FILMS, {n: BLUE for n, _, _ in FILMS})
    return fig(svg(448, 234, b, maxw=448), 'Если два фильма какое-то время идут одновременно, посмотреть можно только один из них.')


def v_pravila():
    x0, u, b, y = 24, 40, '', 26
    P = lambda x, y_: x[2] <= y_[1] or y_[2] <= x[1]
    for name, key, cnt, col in (('раньше начинается', lambda f: f[1], 1, RED), ('самый короткий', lambda f: f[2] - f[1], 2, RED),
                                ('раньше кончается', lambda f: f[2], 3, GREEN)):
        got = []
        for f in sorted(FILMS, key=key):
            if all(P(f, h) for h in got):
                got.append(f)
        assert len(got) == cnt
        b += t(x0, y, name, MUTED, 16, anchor='start') + t(x0 + 10 * u, y, ('1 фильм', '2 фильма', '3 фильма')[cnt - 1], col, 16, anchor='end', weight=700)
        for nm, a, z in got:
            b += bar(x0 + (a - 10) * u, y + 8, (z - a) * u, 28, col, nm, 15)
        y += 66
    b = hours(x0, u, y - 24, 30, range(10, 21)) + b
    return fig(svg(448, y, b, maxw=448), 'Выбрав «Муху», теряем сразу два сеанса. Между «Котом-сыщиком» и «Пиратами» нет ни минуты перерыва, зато успеваем на оба фильма.')


def v_zamena():
    need('Заменим его «Котом-сыщиком»')
    x0, u = 24, 40
    b = hours(x0, u, 170, 26, range(10, 21))
    b += t(x0, 18, 'программа друга', MUTED, 16, anchor='start')
    b += g('fi', 2.0, line(x0 + 4 * u, 76, x0 + 4 * u, 170, GREEN, 2.5, " stroke-dasharray='6 4'"))
    b += bar(x0 + 3 * u, 40, 2 * u, 32, RED, 'Муха', 15)
    b += bar(x0 + 7 * u, 40, 3 * u, 32, BLUE, 'Пельмень', 15)
    b += t(x0, 100, 'после замены', MUTED, 16, anchor='start')
    b += g('fo', 1.3, bar(x0 + 3 * u, 112, 2 * u, 32, RED, 'Муха', 15))
    b += g('fi', 2.0, bar(x0 + u, 112, 3 * u, 32, GREEN, 'Кот-сыщик', 15)) + bar(x0 + 7 * u, 112, 3 * u, 32, BLUE, 'Пельмень', 15)
    return fig(svg(448, 196, b, maxw=448), 'В обоих случаях смотрим два фильма. После замены освобождаемся к 14 часам, на час раньше, и по-прежнему успеваем на «Пельмень».', fx=True)


# ——— глава 5 ———

def flow(J):
    a = m = 0
    out = []
    for nm, w, d, c in J:
        s1, a = a, a + w
        s2 = max(a, m)
        m = s2 + d
        out.append((nm, c, s1, a, s2, m))
    return out


def dve_mashiny(x0, u, y, J, names=True, h=32):
    b = t(x0 - 8, y + 21, 'стирка', MUTED, 15, anchor='end') + t(x0 - 8, y + h + 27, 'сушка', MUTED, 15, anchor='end')
    for nm, c, s1, e1, s2, e2 in flow(J):
        b += bar(x0 + s1 * u, y, (e1 - s1) * u, h, c, nm if names and (e1 - s1) * u > 10.5 * len(nm) else nm[0], 15)
        b += bar(x0 + s2 * u, y + h + 6, (e2 - s2) * u, h, c, nm if names and (e2 - s2) * u > 10.5 * len(nm) else nm[0], 15)
    return b


def v_dve_partii():
    need('Всё готово на **60-й** минуте', 'Всё готово на **90-й** минуте')
    R, K = ('коврик', 10, 40, GOLD), ('штора', 40, 10, BLUE)
    u, x0 = 4.1, 66
    b = dve_mashiny(x0, u, 12, [R, K]) + axis(x0, 92, u, [0, 10, 50, 60])
    b += dve_mashiny(x0, u, 136, [K, R]) + axis(x0, 216, u, [0, 40, 50, 90], unit='минуты')
    for y, a, z in ((50, 0, 10), (12, 50, 60), (174, 0, 40), (136, 50, 90)):
        b += rect(x0 + a * u + 2, y + 2, (z - a) * u - 4, 28, 'none', RED, 1.5, 4, extra=" stroke-dasharray='4 4'")
        if z - a > 20:
            b += t(x0 + (a + z) / 2 * u, y + 22, 'простой', RED, 15)
    return fig(svg(456, 264, b, maxw=456), '«к» — коврик, «ш» — штора. Красным пунктиром обведены простои обеих машин. Чтобы найти время до конца сушки, достаточно посмотреть на одну сушилку.')


def v_chetyre():
    J = [('носки', 20, 50, GOLD), ('джинсы', 40, 80, BLUE), ('скатерти', 90, 60, VIOLET), ('рубашки', 70, 30, GREEN)]
    for (nm, c, s1, e1, s2, e2) in flow(J):
        need(f'| {nm} | {s1}–{e1} | {s2}–{e2} |')
    u, x0 = 1.5, 66
    b = dve_mashiny(x0, u, 34, J)
    b += axis(x0, 114, u, [0, 20, 70, 150, 210, 250], unit='минуты')
    b += t(x0 + 110 * u, 22, 'вся стирка 220', GOLD, 15) + t(x0 + 235 * u, 22, '+ 30', GREEN, 15, weight=700)
    b += line(x0, 28, x0 + 220 * u, 28, GOLD, 2) + line(x0 + 221 * u, 28, x0 + 250 * u, 28, GREEN, 3)
    return fig(svg(456, 162, b, maxw=456), 'На узких полосках оставили первые буквы названий. Между сушкой скатертей и сушкой рубашек виден просвет в 10 минут. Убрать его не получится — рубашки ещё стираются.')


def v_odeyalo():
    jobs = [('платки', 10, 10, BLUE), ('одеяло', 100, 100, GOLD), ('платки', 10, 10, VIOLET)]
    first, blanket, last = flow(jobs)
    assert blanket[2:] == (10, 110, 110, 210)
    assert first[-1] <= blanket[3] and last[3] <= blanket[-1] and last[-1] == 220
    need('стирают с 10-й до 110-й минуты и сушат до 210-й', '200 + 10 + 10 = 220')
    u, x0 = 1.68, 66
    split = blanket[3]
    b = dve_mashiny(x0, u, 46, jobs)
    b += axis(x0, 127, u, [0, split, last[-1]], unit='минуты')
    b += line(x0 + split*u, 27, x0 + split*u, 130, GREEN, 2.5, " stroke-dasharray='5 3'")
    for j, y in ((first, 46), (last, 84)):
        k = 2 if j == first else 4
        x = x0 + j[k]*u
        b += rect(x - 2, y - 3, 10*u+4, 38, 'none', GREEN, 2, 4)
    b += t(x0+55*u, 21, '10 + 100', GREEN, 16, weight=700)
    b += t(x0+165*u, 21, '100 + 10', GREEN, 16, weight=700)
    return fig(svg(456, 176, b, maxw=456), 'Слева от черты считаем время стирки, справа — сушки. Зелёные рамки показывают, какие 10 минут добавила каждая партия платков.')


# ——— глава 6 ———

def v_povara():
    need('`3 + 2 + 2 = 7`', '`3 + 3 = 6`', '`2 + 2 + 2 = 6`')
    u, x0, b = 48, 76, ''
    for m, (nm, A, B) in enumerate((('сначала крупные', (3, 2, 2), (3, 2)), ('3 и 3 вместе', (3, 3), (2, 2, 2)))):
        y = 34 + 134 * m
        b += t(x0, y - 12, nm, MUTED, 16, anchor='start')
        for k, L in enumerate((A, B)):
            b += t(x0 - 8, y + 21 + 36 * k, f'{k + 1}-й', MUTED, 15, anchor='end')
            for d, e in zip(L, ends(L)):
                b += bar(x0 + (e - d) * u, y + 36 * k, d * u, 30, GOLD if d == 3 else BLUE, d, 17)
        T = max(sum(A), sum(B))
        assert T == (7, 6)[m]
        b += line(x0 + T * u, y - 6, x0 + T * u, y + 72, (RED, GREEN)[m], 2.5) + t(x0 + T * u, y + 90, f'{T} часов', (RED, GREEN)[m], 16, weight=700)
    return fig(svg(456, 272, b, maxw=456), 'Правило сразу отдало блюда по 3 часа разным поварам, а из одного такого блюда и блюд по 2 часа ровно 6 не сложить.')


FIGS = {
    'Такой рисунок называют диаграммой Гантта': v_chaynik,
    'Обе стрелки ведут к работе': v_strelki,
    'Чтобы начать заворачивать': v_zavtrak,
    'Всё сходится, и один повар': v_odin,
    'А сумма ожиданий меняется почти вдвое': v_dva_poryadka,
    'Любитель тоста ничего не заметил': v_obmen,
    'Теперь портниха задержала два заказа': v_sroki,
    'готов на 10-й, опоздание 2': v_obmen_sroki,
    'она опоздала всего на день': v_sravnenie,
    'Сейчас перепутаны все три': v_poryadok,
    'если один кончился в 14': v_filmy,
    'Итого 3 фильма': v_pravila,
    'Число фильмов не изменилось': v_zamena,
    'Когда штора была первой': v_dve_partii,
    'Быстрее всех сохнут рубашки': v_chetyre,
    'Получилось ровно 220 минут': v_odeyalo,
    'дало 7 и ошиблось': v_povara,
}


if __name__ == '__main__':
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location('m2h', os.path.join(HERE, '..', '..', '..', 'tools', 'md2html.py'))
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
    from opyty import dobavit
    dobavit(out, MD, 'raspisaniya')
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(FIGS), 'рисунков,', len(out) - len(FIGS), 'опытов,', sum('class="fx' in v for v in out.values()), 'анимаций →', os.path.relpath(VIS))
