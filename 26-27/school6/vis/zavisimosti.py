#!/usr/bin/env python3
"""Иллюстрации учебника «Зависимости и функции» (6 класс, пара 2b) → math6_2b_zavisimosti_uchebnik.vis.json (пишется целиком).

Числа на рисунках вычисляются здесь и сверяются через need с текстом MD.
Анимации показывают, как растёт квадрат, как две горки кеглей образуют прямоугольник и как проходит третий разрез пиццы.

Запуск: python3 26-27/school6/vis/zavisimosti.py
"""
import json, math, os, re

import common
from common import (svg, fig, g, rect, line, row, path, dot, circle, cells, arrow_defs_p,
                    GOLD, BLUE, GREEN, RED, VIOLET, CYAN, GREY, INK, MUTED, DARK)

HERE = os.path.dirname(os.path.abspath(__file__))
MDP = os.path.join(HERE, '..', 'math6_2b_zavisimosti_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math6_2b_zavisimosti_uchebnik.vis.json')
MD = open(MDP).read()


def t(x, y, s, fill=MUTED, size=16, *a, **k):
    return common.t(round(x, 1), round(y, 1), s, fill, max(size, 15), *a, **k)


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()


def need(*ss):
    for s in ss:
        assert s in MD, f'нет в MD: {s!r}'


def box(x, y, w, h, col, op=0.35, sw=1.5, rx=0, stroke=None):
    return rect(round(x, 1), round(y, 1), round(w, 1), round(h, 1), col, stroke or col, sw, rx,
                extra=f" fill-opacity='{op}'")


def arr(x1, y1, x2, y2, col, mid, sw=2):
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, f" marker-end='url(#{mid})'")


# ——— глава 1 ———

def v_mashina():
    need('`f(3) = 3 · 3 = 9`')
    b = [arrow_defs_p('zf1m', [BLUE, GREEN])]
    for k, x in enumerate((2, 3, 4)):
        y = 34 + 62 * k
        b += [t(34, y + 6, x, BLUE, 24, weight=700), arr(56, y, 128, y, BLUE, 'zf1m0'),
              arr(312, y, 384, y, GREEN, 'zf1m1'), t(412, y + 6, x * x, GREEN, 24, weight=700)]
    b += [box(136, 8, 170, 176, GOLD, 0.12, 2, 12), t(221, 84, 'f', GOLD, 34, weight=700),
          t(221, 118, 'x · x', INK, 20), t(34, 206, 'вход'), t(412, 206, 'выход')]
    return fig(svg(446, 214, ''.join(b), maxw=446), 'Имя f — у самого правила. Меняется вход, правило остаётся тем же.')


def v_deliteli():
    n = 6
    d = [k for k in range(1, n + 1) if n % k == 0]
    need(f'`6 → {{{", ".join(map(str, d))}}}`', f'Теперь числу 6 соответствует только одно число, {len(d)}.')
    b, cy = [arrow_defs_p('zf1d', [RED, GREEN])], 108
    for x0, outs, col, m, name in ((40, d, RED, 0, 'делители'), (270, [len(d)], GREEN, 1, 'их количество')):
        b += [circle(x0, cy, 22, BLUE, 2.5, BLUE, extra=" fill-opacity='0.2'"), t(x0, cy + 7, n, INK, 22, weight=700)]
        for k, v in enumerate(outs):
            y = cy + (k - (len(outs) - 1) / 2) * 46
            b += [arr(x0 + 26, cy + (y - cy) * .2, x0 + 100, y, col, f'zf1d{m}'), t(x0 + 118, y + 7, v, col, 22, weight=700)]
        b.append(t(x0 + 60, 214, name, col, 16))
    return fig(svg(430, 226, ''.join(b), maxw=440), 'Слева каждая стрелка ведёт к отдельному делителю. Справа одна стрелка ведёт к числу этих делителей.')


# ——— глава 2 ———

def v_verevka():
    """Сложенная вдвое верёвка: сгиб слева, x разрезов; кусок со сгибом золотой."""
    need('| кусков `f(x)` | 1 | 3 | 5 | 7 | 9 |')
    b, x0, x1, r = [], 92, 400, 13
    for n in range(4):
        y = 34 + 66 * n
        xs = [x0 + (x1 - x0) * k / (n + 1) for k in range(n + 2)]
        gap = 5
        e = xs[1] - (gap if n else 0)
        b.append(f"<path d='M{e:.1f},{y - r} L{x0 + r},{y - r} A{r},{r} 0 0 0 {x0 + r},{y + r} L{e:.1f},{y + r}' "
                 f"fill='none' stroke='{GOLD}' stroke-width='7' stroke-linecap='butt'/>")
        for k in range(1, n + 1):
            a, z = xs[k] + gap, xs[k + 1] - (gap if k < n else 0)
            for s in (-r, r):
                b.append(line(round(a, 1), y + s, round(z, 1), y + s, BLUE, 7))
            b.append(line(round(xs[k], 1), y - 26, round(xs[k], 1), y + 26, RED, 2, " stroke-dasharray='5 4'"))
        b += [t(44, y + 6, f'x = {n}', MUTED, 17), t(432, y + 7, 2 * n + 1, GREEN, 22, weight=700)]
    return fig(svg(456, 266, ''.join(b), maxw=456),
               'Золотой кусок со сгибом остаётся всегда — он и есть единица. Каждый красный разрез добавляет два синих куска.')


def v_ugolok():
    need('| `f(x)` | 1 | 3 | 5 | 7 |')
    c, x, b = 24, 12, []
    base = 18 + 4 * c
    for n in range(1, 5):
        for i in range(n):
            if i:
                b += [box(x + i * c, base - c, c, c, BLUE, 0.45), box(x, base - (i + 1) * c, c, c, VIOLET, 0.45)]
        b += [box(x, base - c, c, c, GOLD, 0.85), t(x + n * c / 2, base + 24, 2 * n - 1, GREEN, 18, weight=700)]
        x += n * c + 28
    return fig(svg(x - 10, base + 34, ''.join(b), maxw=430),
               'Золотая клетка входит в обе стороны, поэтому в сумме сторон её посчитали дважды.')


def v_brevno():
    need('| кусков бревна | 2 | 3 | 4 | 5 |', '| кусков бублика | 1 | 2 | 3 | 4 |')
    b, n = [], 3
    y, h, x0, w = 78, 40, 14, 188
    for k in range(n + 1):
        b += [box(x0 + k * w / 4 + 3, y, w / 4 - 6, h, BLUE, 0.4, rx=4), t(x0 + (k + .5) * w / 4, y + 27, k + 1, INK, 18)]
    for k in range(1, n + 1):
        b.append(line(x0 + k * w / 4, y - 14, x0 + k * w / 4, y + h + 14, RED, 2, " stroke-dasharray='5 4'"))
    cx, cy, R, r = 330, 98, 72, 38
    for k in range(n):
        a0, a1 = (math.radians(-90 + 120 * k + 5), math.radians(-90 + 120 * (k + 1) - 5))
        P = lambda q, a: f'{cx + q * math.cos(a):.1f},{cy + q * math.sin(a):.1f}'
        b.append(f"<path d='M{P(R, a0)} A{R},{R} 0 0 1 {P(R, a1)} L{P(r, a1)} A{r},{r} 0 0 0 {P(r, a0)} Z' "
                 f"fill='{GOLD}' fill-opacity='0.4' stroke='{GOLD}' stroke-width='1.5'/>")
        am = (a0 + a1) / 2
        b.append(t(cx + 55 * math.cos(am), cy + 55 * math.sin(am) + 6, k + 1, INK, 18))
        a = math.radians(-90 + 120 * k)
        b.append(line(*[round(v, 1) for v in (cx + 28 * math.cos(a), cy + 28 * math.sin(a), cx + 82 * math.cos(a), cy + 82 * math.sin(a))],
                      RED, 2, " stroke-dasharray='5 4'"))
    b += [t(108, 200, '3 разреза, 4 куска', BLUE, 17), t(330, 200, '3 разреза, 3 куска', GOLD, 17)]
    return fig(svg(430, 212, ''.join(b), maxw=440), 'Первый разрез бревна даёт два куска, а первый разрез бублика только размыкает кольцо.')


# ——— глава 3 ———

def v_kvadraty():
    need('Прибавки здесь `3`, `5`, `7`, `9`')
    c, x0, y0, b = 34, 14, 12, []
    cols = [GREY, GOLD, BLUE, VIOLET, GREEN]
    for k in range(5):
        layer = [(k, j) for j in range(k)] + [(i, k) for i in range(k + 1)]
        cnt = len(layer)
        assert cnt == 2 * k + 1 and cnt == (k + 1)**2 - k**2
        part = [box(x0 + i * c, y0 + j * c, c, c, cols[k], 0.45) for i, j in layer]
        part += [box(214, y0 + 5 + k * c, 22, 22, cols[k], 0.6),
              t(250, y0 + 22 + k * c, (f'+ {cnt}' if k else '1'), cols[k] if k else MUTED, 18, anchor='start', weight=700),
              t(312, y0 + 22 + k * c, f'всего {(k + 1) ** 2}', MUTED, 17, anchor='start')]
        b.append(g('fi', .8 * k, ''.join(part)) if k else ''.join(part))
    return fig(svg(400, 194, ''.join(b), maxw=420), 'Стороны каждого следующего уголка длиннее на клетку. Отсюда две лишние клетки в каждом новом уголке.', fx=True)


def v_kegli():
    need('В нём `4 · 5 = 20` кеглей')
    n, c, x0, y0 = 4, 34, 40, 34
    a = ''.join(dot(x0 + i * c, y0 + j * c, 12, GOLD) for j in range(n) for i in range(j + 1))
    dx = 210
    cp = ''.join(dot(x0 + i * c + dx, y0 + j * c, 12, BLUE) for j in range(n) for i in range(j + 1, n + 1))
    assert sum(j + 1 for j in range(n)) * 2 == n * (n + 1) == 20
    # без анимации копия стоит уже в прямоугольнике: сдвиг задан классом sl
    b = a + g('sl', 1.6, cp, f';--to:translate({-dx}px,0px)')
    for j in range(n):
        y = y0 + j * c + 6
        left, right = j + 1, n - j
        assert left + right == n + 1
        b += g('fi', 2.95 + j * .22, t(246, y, left, GOLD, 18, weight=700)
               + t(272, y, '+', MUTED, 18) + t(298, y, right, BLUE, 18, weight=700)
               + t(324, y, '=', MUTED, 18) + t(350, y, n + 1, GREEN, 18, weight=700))
    b += g('fi', 2.95, rect(x0 - 19, y0 - 19, (n + 1) * c + 4, n * c + 4, 'none', GREEN, 2, 8)
           + t(x0 + 2 * c, y0 + n * c + 14, '4 ряда по 5', GREEN, 18, weight=700))
    return fig(svg(430, 200, b, maxw=440), 'Синяя копия дополняет каждый ряд до пяти. Убывает синих ровно столько, сколько прибавляется золотых.', fx=True)


def v_picca():
    need('`4 + 3 = 7`')
    R, b = 62, []

    def inter(p, d, c):
        # пересечения прямой p + s·d с окружностью радиуса R
        B = p[0] * d[0] + p[1] * d[1]
        q = math.sqrt(B * B - (p[0] ** 2 + p[1] ** 2 - R * R))
        return [(c[0] + p[0] + s * d[0], c[1] + p[1] + s * d[1]) for s in (-B - q, -B + q)]
    L = []
    for ang in (90, 210, 330):                       # три прямые на расстоянии 16 от центра
        a = math.radians(ang)
        L.append(((16 * math.cos(a), 16 * math.sin(a)), (-math.sin(a), math.cos(a))))
    side = lambda q, l: (q[0] - l[0][0]) * l[0][0] + (q[1] - l[0][1]) * l[0][1] > 0
    for n in (1, 2, 3):
        c = (74 + (n - 1) * 148, 72)
        b.append(circle(*c, R, GOLD, 2.5, GOLD, extra=" fill-opacity='0.18'"))
        for k in range(n):
            p, q = inter(*L[k], c)
            seg = line(*[round(v, 1) for v in (*p, *q)], RED if k == n - 1 else MUTED, 2.5,
                       " pathLength='100'" if k == 2 else '')
            b.append(g('dr', .6, seg, ';--dur:2s') if k == 2 else seg)
            if k == 2:
                # Два старых разреза пересекают новый в разных точках внутри пиццы.
                for r0, _ in L[:2]:
                    r1, v1 = L[k]
                    f = sum(z*z for z in r0) - sum(x*y for x,y in zip(r0, r1))
                    u = f / sum(x*y for x,y in zip(r0, v1))
                    x, y = (r1[i] + u*v1[i] for i in range(2))
                    assert x*x + y*y < R*R
                    b.append(g('fi', 2.55, dot(c[0]+x, c[1]+y, 3.5, GOLD)))
        reg = {}
        for i in range(-R, R + 1, 2):
            for j in range(-R, R + 1, 2):
                if i * i + j * j < (R - 3) ** 2:
                    reg.setdefault(tuple(side((i, j), l) for l in L[:n]), []).append((i, j))
        assert len(reg) == {1: 2, 2: 4, 3: 7}[n]
        for m, pts in enumerate(sorted(reg.values(), key=lambda v: (round(sum(p[1] for p in v) / len(v) / 20), sum(p[0] for p in v) / len(v))), 1):
            label = t(c[0] + sum(p[0] for p in pts) / len(pts), c[1] + sum(p[1] for p in pts) / len(pts) + 5, m, INK, 15)
            b.append(g('fi', 3.1, label) if n == 3 else label)
        cuts = t(c[0], 162, f'разрезов {n}', MUTED, 16)
        b.append(g('fi', 2.55, cuts) if n == 3 else cuts)
        total = t(c[0], 186, f'кусков {len(reg)}', GREEN, 17, weight=700)
        b.append(g('fi', 3.1, total) if n == 3 else total)
    return fig(svg(444, 196, ''.join(b), maxw=450), 'Красным показан новый разрез. На третьем разрезе две точки пересечения. Он проходит через три куска.', fx=True)


# ——— глава 4 ———

def ring(cx, cy, R, names, hot, prefix, start=-90, col=GOLD, r=24, size=17):
    n, b = len(names), [arrow_defs_p(prefix, [MUTED])]
    P = [(cx + R * math.cos(math.radians(start + 360 * k / n)), cy + R * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]
    for k in range(n):
        (x1, y1), (x2, y2) = P[k], P[(k + 1) % n]
        d = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        b.append(arr(x1 + ux * (r + 3), y1 + uy * (r + 3), x2 - ux * (r + 4), y2 - uy * (r + 4), MUTED, prefix + '0', 1.8))
    for k, (x, y) in enumerate(P):
        cc = hot.get(k, MUTED)
        b += [circle(x, y, r, cc, 2.5 if k in hot else 1.5, cc if k in hot else DARK, extra=" fill-opacity='0.25'" if k in hot else ''),
              t(x, y + 6, names[k], INK, size, weight=700 if k in hot else None)]
    return ''.join(b), P


def v_nedelya():
    need('`100 = 7 · 14 + 2`')
    b, P = ring(150, 142, 102, ['ср', 'чт', 'пт', 'сб', 'вс', 'пн', 'вт'], {0: BLUE, 2: GREEN}, 'zf4n')
    b += (t(150, 136, '14 полных', GOLD, 17, weight=700) + t(150, 158, 'кругов', GOLD, 17, weight=700)
          + t(290, 60, 'сегодня — среда', BLUE, 16, anchor='start') + t(290, 118, '14 кругов — среда', GOLD, 16, anchor='start')
          + t(290, 176, 'ещё 2 шага: пятница', GREEN, 16, anchor='start'))
    return fig(svg(468, 284, b, maxw=468), 'Полный круг ничего не меняет, поэтому от 100 дней остаются 2.')


def v_cifry():
    need('после `6` всегда идёт `2`')
    b, _ = ring(110, 104, 72, ['2', '4', '8', '6'], {1: GREEN, 3: GOLD}, 'zf4c', size=22)
    for k, (r_, d) in enumerate(((1, 2), (2, 4), (3, 8), (0, 6))):
        b += t(236, 44 + 40 * k, f'остаток {r_}: цифра {d}', {2: GREEN, 0: GOLD}.get(r_, MUTED), 17, anchor='start',
               weight=700 if r_ in (0, 2) else None)
    return fig(svg(430, 208, b, maxw=440), 'При положительном показателе остаток 0 означает, что закончен полный круг.')


# ——— глава 5 ———

def v_stupeni():
    need('| лодок `f(x)` | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 3 |')
    c, x0, y0, b = 32, 66, 128, []
    for x in range(1, 13):
        f = -(-x // 4)
        X = x0 + (x - 1) * c
        col = (BLUE, VIOLET, GREEN)[f - 1]
        b += [box(X + 2, y0 - f * 34, c - 4, f * 34, col, 0.35), t(X + c / 2, y0 + 22, x, MUTED, 15),
              t(X + c / 2, y0 - f * 34 - 8, f, col, 16, weight=700)]
    b += [t(30, y0 + 22, 'людей', MUTED, 15), t(30, y0 - 12, 'лодок', MUTED, 15), line(x0, y0, x0 + 12 * c, y0, MUTED, 1.5)]
    return fig(svg(460, 160, ''.join(b), maxw=460), 'Пятый человек заставляет взять вторую лодку, девятый — третью.')


def v_kupe():
    need('`23 = 4 · 5 + 3`', '`24 = 4 · 6 + 0`')
    b, c, gx, gy = [], 30, 146, 84
    for k in range(6):
        x, y = 12 + (k % 3) * gx, 34 + (k // 3) * gy
        for m in range(4):
            n = 4 * k + m + 1
            hot = {23: GOLD, 24: GREEN}.get(n)
            b += [box(x + m * c, y, c, 34, hot or GREY, 0.75 if hot else 0.15, stroke=hot or MUTED),
                  t(x + (m + .5) * c, y + 23, n, DARK if hot else INK, 16, weight=700 if hot else None)]
        b.append(t(x + 2 * c, y - 9, f'купе {k + 1}', INK if k == 5 else MUTED, 15))
    return fig(svg(436, 166, ''.join(b), maxw=446), 'Место 24 закрывает шестое купе: остаток 0 — это последнее место.')


def v_doski():
    need('| номер доски `f(x)` | 1 | 2 | 4 | 5 | 7 | 8 |')
    b, w = [], 34
    k = 0
    for n in range(1, 13):
        x = 14 + (n - 1) * w + (n - 1) // 3 * 8
        red = n % 3 == 0
        k += not red
        pts = [(x, 40), (x + (w - 4) / 2, 24), (x + w - 4, 40), (x + w - 4, 118), (x, 118)]
        b.append(path(pts, RED if red else INK, 1.6, RED if red else INK, extra=f" fill-opacity='{0.55 if red else 0.12}'"))
        b.append(t(x + 15, 84, n, INK, 16))
        if not red:
            b.append(t(x + 15, 142, k, GREEN, 16, weight=700))
    b.append(t(222, 168, 'зелёным — какая белая по счёту', GREEN, 15))
    return fig(svg(456, 178, ''.join(b), maxw=460), 'В каждой тройке досок две белые.')


def v_ulitka():
    need('| вечером, м | 3 | 4 | 5 | 6 |', '`x = 8`')
    H, u, x0, dx, y0 = 10, 20, 52, 48, 236
    Y = lambda h: y0 - h * u
    b = [line(x0 - 8, Y(H), 446, Y(H), GREEN, 2, " stroke-dasharray='6 4'"), t(x0 - 14, Y(H) + 5, 10, GREEN, 16, anchor='end', weight=700),
         line(x0 - 8, Y(0), 446, Y(0), MUTED, 1.8), t(x0 - 14, Y(0) + 5, 0, MUTED, 16, anchor='end')]
    h, day = 0, 0
    while True:
        day += 1
        x = x0 + (day - 1) * dx
        b += [line(x + 6, Y(h), x + 26, Y(h + 3), GOLD, 3.5), t(x + 16, Y(0) + 22, day, GOLD, 16)]
        h += 3
        if h >= H:
            b.append(dot(x + 26, Y(h), 6, GREEN))
            break
        b.append(t(x + 38, Y(h) + 5, h, GOLD, 15))
        b.append(line(x + 26, Y(h), x + dx + 6, Y(h - 2), BLUE, 2.2, " stroke-dasharray='4 4'"))
        h -= 2
    assert day == 8 and h == 10
    b.append(t(250, Y(0) + 46, 'день', GOLD, 15))
    return fig(svg(456, 290, ''.join(b), maxw=460), 'Жёлтым — подъём днём, синим — сползание ночью. Последней ночи нет.')


# ——— глава 6 ———

def v_spichki():
    need('| спичек `f(x)` | 4 | 7 | 10 | 13 |')
    c, x0, y0, b = 74, 30, 24, []
    cols = [BLUE, VIOLET, CYAN, GREEN]
    s = lambda x1, y1, x2, y2, col: line(x1, y1, x2, y2, col, 6, " stroke-linecap='round'")
    b.append(s(x0, y0 + 9, x0, y0 + c - 9, GOLD))
    for k, col in enumerate(cols):
        x = x0 + k * c
        b += [s(x + 9, y0, x + c - 9, y0, col), s(x + 9, y0 + c, x + c - 9, y0 + c, col), s(x + c, y0 + 9, x + c, y0 + c - 9, col),
              t(x + c / 2, y0 + c / 2 + 6, '+ 3', col, 18, weight=700)]
    b.append(t(x0, y0 + c + 32, 1, GOLD, 18, weight=700))
    return fig(svg(360, 140, ''.join(b), maxw=400), 'К золотой спичке каждый раз приставляем ещё три. В следующем квадрате правая сторона предыдущего становится левой.')


def v_diagonali():
    need('Из `x` вершин остаётся `x − 3`')
    cx, cy, R = 120, 112, 88
    P = [(cx + R * math.cos(math.radians(-90 + 60 * k)), cy + R * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]
    b = [path(P, MUTED, 2)]
    for k in (2, 3, 4):
        b.append(line(*[round(v, 1) for v in (*P[0], *P[k])], GREEN, 2.5))
    for k, p in enumerate(P):
        b.append(dot(*p, 8, GOLD if k == 0 else RED if k in (1, 5) else GREEN))
    for k, (s, col) in enumerate((('сама вершина', GOLD), ('две соседки', RED), ('6 − 3 = 3 диагонали', GREEN))):
        b += [dot(246, 72 + 40 * k, 7, col), t(262, 78 + 40 * k, s, col, 17, anchor='start')]
    return fig(svg(440, 218, ''.join(b), maxw=440), 'Шестиугольник: из шести вершин три не годятся.')


FIGS = {
    'f(3) = 3 · 3 = 9': v_mashina,
    'Теперь числу 6 соответствует только одно': v_deliteli,
    'На развёрнутой верёвке': v_verevka,
    'В двух сторонах по x клеток': v_ugolok,
    'Почему у бублика нет единицы': v_brevno,
    'Прибавки здесь 3, 5, 7, 9': v_kvadraty,
    'Получился прямоугольник из 4 рядов': v_kegli,
    'Чтобы получить все 7 кусков': v_picca,
    'За 14 полных недель снова придёт среда': v_nedelya,
    'после 6 всегда идёт 2': v_cifry,
    'Число лодок четыре раза подряд': v_stupeni,
    'Все 24 места ровно заполняют шесть купе': v_kupe,
    'Разобьём забор на группы по 3 доски': v_doski,
    'За 7 суток улитка окажется': v_ulitka,
    'Положим сначала левую спичку': v_spichki,
    'Посмотрим на одну вершину': v_diagonali,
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
    dobavit(out, MD, 'zavisimosti')
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(FIGS), 'рисунков,', sum('class="fx' in v for v in out.values()), 'анимации,',
          len(out) - len(FIGS), 'опытов →', os.path.relpath(VIS))
