#!/usr/bin/env python3
"""Иллюстрации учебника «Игры и выигрышные стратегии» (6 класс, пара 9) → math6_9_igry_uchebnik.vis.json (пишется целиком).

Сквозные цвета: GREEN — плюс (выигрышная позиция), RED — минус (проигрышная), GOLD — то, на что смотрим,
BLUE — ход Первого, VIOLET — ход Второго. Знаки на досках и полосах считаются здесь перебором, а не вписываются руками.
Анимации показывают лучи ферзя, зеркальный ответ и доказательство периода.

Запуск: python3 26-27/school6/vis/igry.py
"""
import json, math, os, re
from functools import lru_cache

import common
from common import (svg, fig, g, rect, line, path, dot, circle, brace, arrow_defs_p,
                    GOLD, BLUE, GREEN, RED, VIOLET, CYAN, GREY, INK, MUTED, DARK)

HERE = os.path.dirname(os.path.abspath(__file__))
MDP = os.path.join(HERE, '..', 'math6_9_igry_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math6_9_igry_uchebnik.vis.json')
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


def arc(x1, x2, y, h, col, mid):
    return (f"<path d='M{x1:.1f},{y} Q{(x1 + x2) / 2:.1f},{y - 2 * h} {x2:.1f},{y}' fill='none' stroke='{col}' "
            f"stroke-width='2.2' marker-end='url(#{mid})'/>")


def arr(x1, y1, x2, y2, col, mid, sw=2.4):
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, f" marker-end='url(#{mid})'")


def solver(moves, end=False):
    @lru_cache(None)
    def win(p):
        q = moves(p)
        return any(not win(x) for x in q) if q else end
    return win


def heap(steps):
    return lambda k: [k - s for s in steps if k >= s]


def cell(x, y, c, plus, op=0.32):
    col = GREEN if plus else RED
    return box(x, y, c, c, col, op if plus else 0.6, 1.2) + t(x + c / 2, y + c / 2 + 7, '+' if plus else '−', INK, 21, weight=700)


def strip(x, y, c, win, n):
    return ''.join(cell(x + k * c, y, c, win(k)) + t(x + (k + .5) * c, y + c + 20, k) for k in range(n))


# ——— глава 1 ———

def v_marki():
    """Два разрыва: 1 кусок → 2 → 3."""
    need('`12 − 1 = 11`')
    c, b = 24, []
    y = 30

    def sheet(x, yy, w, h, col):
        out = box(x, yy, w * c, h * c, col, 0.35, 2)
        for i in range(1, w):
            out += line(x + i * c, yy, x + i * c, yy + h * c, MUTED, 1, " stroke-dasharray='3 4'")
        for j in range(1, h):
            out += line(x, yy + j * c, x + w * c, yy + j * c, MUTED, 1, " stroke-dasharray='3 4'")
        return out
    b.append(arrow_defs_p('ig1m', [MUTED]))
    b += [sheet(8, y, 4, 3, BLUE), t(56, 138, '1 кусок', INK, 17)]
    b.append(arr(112, y + 36, 136, y + 36, MUTED, 'ig1m0'))
    b += [sheet(146, y, 1, 3, GOLD), sheet(146 + c + 10, y, 3, 3, BLUE), t(199, 138, '2 куска', INK, 17)]
    b.append(arr(260, y + 36, 284, y + 36, MUTED, 'ig1m0'))
    b += [sheet(294, y, 1, 3, GOLD), sheet(294 + c + 10, y - 5, 3, 1, VIOLET), sheet(294 + c + 10, y + c + 5, 3, 2, BLUE),
          t(347, 138, '3 куска', INK, 17)]
    return fig(svg(410, 148, ''.join(b), maxw=430), 'Рвут всегда один кусок, остальные лежат нетронутыми. Поэтому прибавляется ровно один.')


# ——— глава 2 ———

def v_polosa():
    need('Минусы стоят на числах 0, 3, 6, 9')
    w, c, x0, y = solver(heap((1, 2))), 42, 12, 66
    b = [arrow_defs_p('ig2p', [BLUE]), strip(x0, y, c, w, 10)]
    X = lambda k: x0 + (k + .5) * c
    for k in (1, 2, 4, 5, 7, 8):
        to = k - k % 3
        assert w(k) and not w(to)
        b.append(arc(X(k) - 3, X(to) + (7 if k % 3 == 1 else 0), y - 4, 14 if k % 3 == 1 else 26, BLUE, 'ig2p0'))
    return fig(svg(444, 136, ''.join(b), maxw=460), 'Из каждого плюса есть ход прямо в минус. Из минуса такого хода нет: до соседнего минуса три клетки.')


def v_troiki():
    """17 камешков: два берёт Первый, остальные — тройки (ход соперника + ответ)."""
    need('`17 = 3 · 5 + 2`')
    b, r, d = [], 9, 24
    y = 40
    x = 40
    for k in range(2):
        b.append(circle(x + k * d, y, r, BLUE, 2, BLUE))
    b.append(t(x + d / 2, y + 44, 'первый ход', BLUE, 15))
    x += 2 * d + 40
    for i, a in enumerate((1, 2, 2, 1, 2)):
        yy = y if i < 3 else y + 92
        xx = x + (i if i < 3 else i - 3) * 106
        for k in range(3):
            col = VIOLET if k < a else BLUE
            b.append(circle(xx + k * d, yy, r, col, 2, col))
        b.append(box(xx - 16, yy - 17, 2 * d + 32, 34, MUTED, 0, 1.5, 12))
        b.append(t(xx + d, yy + 44, f'{a} + {3 - a}', INK, 17))
    b.append(t(x + 236, y + 98, '5 · 3 = 15', INK, 18, weight=700))
    return fig(svg(424, 186, ''.join(b), maxw=440), 'Фиолетовые взял соперник, синие — Первый. В каждой рамке вместе всегда три, как бы соперник ни выбирал.')


def v_sorok():
    need('`4, 10, 16, 22, 28, 34, 40`')
    xs = [0] + list(range(4, 41, 6))
    X = lambda v: 24 + v * 10
    b = [arrow_defs_p('ig2s', [BLUE]), line(X(0) - 8, 78, X(40) + 8, 78, MUTED, 1.6)]
    for v in range(41):
        b.append(line(X(v), 74, X(v), 82, MUTED, 1))
    for a, z in zip(xs, xs[1:]):
        b.append(arc(X(a), X(z), 70, 16, BLUE if a == 0 else GOLD, 'ig2s0') if a == 0 else
                 f"<path d='M{X(a)},70 Q{X((a + z) / 2)},38 {X(z)},70' fill='none' stroke='{GOLD}' stroke-width='2'/>")
        b.append(t(X((a + z) / 2), 44, f'+{z - a}', BLUE if a == 0 else GOLD, 16))
    for v in xs:
        b += [dot(X(v), 78, 5, MUTED if v == 0 else RED), t(X(v), 106, v, INK, 17)]
    return fig(svg(448, 116, ''.join(b), maxw=460), 'Синяя дуга — первый ход. Каждая золотая дуга — два хода вместе. Например, чтобы от 4 дойти до 10, один игрок прибавил 2, другой — 4.')


# ——— глава 3 ———

def king(p):
    return [q for q in ((p[0] - 1, p[1]), (p[0], p[1] - 1), (p[0] - 1, p[1] - 1)) if min(q) >= 0]


def queen(p):
    x, y = p
    return ([(x - k, y) for k in range(1, x + 1)] + [(x, y - k) for k in range(1, y + 1)]
            + [(x - k, y - k) for k in range(1, min(p) + 1)])


C, BX, BY, N = 44, 34, 10, 6
PX = lambda x: BX + (x + .5) * C
PY = lambda y: BY + (N - .5 - y) * C


def numbers():
    return ''.join(t(PX(k), BY + N * C + 21, k) + t(BX - 14, PY(k) + 6, k) for k in range(N))


def sq(p, win):
    return cell(BX + p[0] * C, BY + (N - 1 - p[1]) * C, C, win(p))


def check_ascii(win, k):
    blk = re.findall(r'```\n(.*?)```', MD, re.S)[k].strip().split('\n')
    assert len(blk) == N + 1 and blk[-1].split() == list(map(str, range(N)))
    for y in range(N):
        assert blk[N - 1 - y].split('|')[0].strip() == str(y)
        assert re.findall('[+−]', blk[N - 1 - y]) == ['−+'[win((x, y))] for x in range(N)]


def v_korol():
    w = solver(king)
    check_ascii(w, 0)
    b = [arrow_defs_p('ig3k', [GOLD]), ''.join(sq((x, y), w) for x in range(N) for y in range(N)), numbers(),
         rect(BX + 5 * C, BY + C, C, C, 'none', GOLD, 3.5), arr(PX(5) + 2, PY(4) + 14, PX(4) - 2, PY(4) + 14, GOLD, 'ig3k0', 2.6)]
    return fig(svg(312, 306, ''.join(b), maxw=340), 'Соседних минусов нет ни по стороне, ни по углу. А рядом с каждым плюсом минус есть слева, снизу или по диагонали влево-вниз.', zamena=True)


def v_ferz():
    w = solver(queen)
    check_ascii(w, 1)
    b = [box(BX + x * C, BY + y * C, C, C, GREY, 0.08, 1) for x in range(N) for y in range(N)]
    b.append(numbers())
    # Сначала нарисуем фон всех клеток и лучи, поверх них — по одному знаку.
    signs = []
    def reveal(group, delay):
        if not group:
            return
        tiles, tokens = [], []
        for x, y in group:
            col = GREEN if w((x, y)) else RED
            tiles.append(box(BX + x * C, BY + (N - 1 - y) * C, C, C, col, .32 if col == GREEN else .6, 1.2))
            tokens.append(t(PX(x), PY(y) + 7, '+' if col == GREEN else '−', INK, 21, weight=700,
                            extra=" stroke='#0d1117' stroke-width='4' paint-order='stroke'"))
        b.append(g('fi', round(delay, 1), ''.join(tiles)))
        signs.append(g('fi', round(delay, 1), ''.join(tokens)))
    seen, d = set(), 0.3
    for group in ([(0, 0)], [(1, 2), (2, 1)], [(3, 5), (5, 3)]):
        assert all(not w(m) and m not in seen for m in group)
        reveal(group, d)
        seen |= set(group)
        rays, new = '', []
        for m in group:
            for dx, dy in ((1, 0), (0, 1), (1, 1)):
                k = 0
                while max(m[0] + dx * (k + 1), m[1] + dy * (k + 1)) < N:
                    k += 1
                    q = (m[0] + dx * k, m[1] + dy * k)
                    assert m in queen(q) and w(q)
                    if q not in seen:
                        new.append(q)
                        seen.add(q)
                if k:
                    rays += line(PX(m[0]), PY(m[1]), PX(m[0] + dx * k), PY(m[1] + dy * k), GOLD, 2, " stroke-opacity='0.55'")
        if rays:
            b.append(g('fi', round(d + .6, 1), rays))
        reveal(new, d + .95)
        d += 1.8
    assert len(seen) == N * N
    b.extend(signs)
    b.append(circle(PX(5), PY(4), 19, INK, 2.5, dash='5 4'))
    return fig(svg(312, 306, ''.join(b), maxw=340),
               'Жёлтые лучи выходят из минусов. Двигаясь по лучу обратно к его началу, ферзь одним ходом попадает в минус. Пунктиром обведена клетка, где он стоит.', fx=True, zamena=True)


# ——— глава 4 ———

def bulb(x, y, k, col=None):
    return ((dot(x, y, 15, col, " fill-opacity='0.75'") if col else '') + circle(x, y, 15, col or MUTED, 2)
            + t(x, y + 38, k, MUTED))


def v_lampy():
    need('включили 1 и 2 — он включает 9 и 8, включили 6 — он включает 4')
    X = lambda k: 24 + (k - 1) * 48
    b, y = [arrow_defs_p('ig4l', [MUTED])], 84
    b += [bulb(X(k), y, k) for k in range(1, 10)]
    # Загорается середина, потом две слева. Лишь затем виден ответ.
    for group, color, delay in (((5,), GOLD, .3), ((1, 2), VIOLET, 1.25), ((9, 8), BLUE, 3.25)):
        b.append(g('fi', delay, ''.join(circle(X(k), y, 15, color, 2, color) for k in group)))
    for a, h in ((1, 30), (2, 20)):
        b.append(g('fi', 2.05 + (a - 1) * .35, arc(X(a), X(10 - a), y - 22, h, MUTED, 'ig4l0')))
    b.append(line(X(5), y - 34, X(5), y + 18, GOLD, 2, " stroke-dasharray='5 4'"))
    return fig(svg(432, 138, ''.join(b), maxw=450), 'Средняя лампочка делит ряд пополам. Фиолетовые включил соперник. Синие — зеркальный ответ Первого.', fx=True)


def chair(x, y, k, state=None):
    col = {None: MUTED, 'm': GOLD, 'v': VIOLET, 'x': RED}[state]
    out = path([(x - 14, y - 22), (x - 14, y + 18), (x - 14, y), (x + 14, y), (x + 14, y + 18)], col if state != 'x' else GREY, 3, closed=False)
    if state in ('m', 'v'):
        out += dot(x + 2, y - 11, 9, col) + dot(x - 5, y - 20, 4, col) + dot(x + 9, y - 20, 4, col)
    if state == 'x':
        out += line(x - 5, y - 16, x + 9, y - 2 - 2, RED, 3) + line(x + 9, y - 16, x - 5, y - 4, RED, 3)
    return out + t(x, y + 40, k, MUTED)


def v_stul_slom():
    need('Отражение — стул 4, но он соседний')
    X = lambda k: 40 + (k - 1) * 62
    b = [chair(X(k), 60, k, {2: 'x', 3: 'm', 4: 'x'}.get(k)) for k in range(1, 7)]
    b.append(line((X(3) + X(4)) / 2, 14, (X(3) + X(4)) / 2, 106, GOLD, 2, " stroke-dasharray='5 4'"))
    return fig(svg(390, 112, ''.join(b), maxw=410), 'Медведь на стуле 3 занял бы в зеркале стул 4. Но оба соседних стула, 2 и 4, уже под запретом.')


def v_stul_kray():
    need('Стул 2 теперь под запретом, остались 4 стула подряд: 3, 4, 5, 6')
    X = lambda k: 40 + (k - 1) * 62
    b = [chair(X(k), 40, k, {1: 'm', 2: 'x'}.get(k)) for k in range(1, 7)]
    b.append(brace(X(3) - 20, X(6) + 20, 92, 'ещё ровно 2 хода', up=False, col=GREEN, size=16))
    return fig(svg(390, 136, ''.join(b), maxw=410), 'У крайнего медведя только один соседний стул, и остаётся участок, где число ходов известно.')


# ——— глава 5 ———

def pile(x, y, n, col, gone=0, per=3, r=8, d=20):
    """Кучка n камешков рядами по per снизу вверх; последние gone — забранные (пустые кружки)."""
    out = ''
    for k in range(n):
        cx, cy = x + (k % per) * d, y - (k // per) * d
        out += circle(cx, cy, r, GREY, 1.6, dash='3 3') if k >= n - gone else circle(cx, cy, r, col, 2, col)
    return out


def v_nim2():
    need('Первый берёт 3 камешка из кучки в 9 и оставляет 6 и 6')
    y = 72
    b = [arrow_defs_p('ig5n', [MUTED]), pile(24, y, 6, GOLD), pile(118, y, 9, GOLD, 3), t(44, 108, 6, INK, 18), t(138, 108, '9 → 6', INK, 18),
         arr(186, 52, 226, 52, MUTED, 'ig5n0'),
         pile(256, y, 6, GOLD, 2), pile(350, y, 6, GOLD, 2), t(276, 108, '6 → 4', VIOLET, 18), t(370, 108, '6 → 4', BLUE, 18)]
    return fig(svg(414, 120, ''.join(b), maxw=430), 'Слева первый ход. Справа соперник взял 2 камешка, и Первый взял столько же из другой кучки.')


PC = {4: VIOLET, 2: GOLD, 1: CYAN}
parts = lambda k: [q for q in (4, 2, 1) if k & q]


def brick_table(heaps, y0, x0=62, new=None):
    """Строка — кучка, столбцы — части 4, 2, 1 брусками длиной в число камешков."""
    u, xs, b = 26, {4: x0, 2: x0 + 4 * 26 + 22, 1: x0 + 6 * 26 + 44}, ''
    for i, h in enumerate(heaps):
        y = y0 + i * 36
        b += t(x0 - 32, y + 20, h, INK, 20, weight=700)
        for q in (4, 2, 1):
            if q in parts(h):
                b += box(xs[q], y, q * u, 26, PC[q], 0.45, 1.6, 5) + t(xs[q] + q * u / 2, y + 19, q, INK, 17, weight=600)
            else:
                b += rect(xs[q], y, q * u, 26, 'none', GREY, 1, 5, " stroke-dasharray='3 4' stroke-opacity='0.5'")
    return b, xs, u


def v_sekret():
    need('`1, 4, 5` — это `1`, `4` и `4 + 1`: две четвёрки, две единицы')
    hs = (1, 4, 5)
    b, xs, u = brick_table(hs, 12)
    y = 12 + 3 * 36 + 18
    for q in (4, 2, 1):
        k = sum(q in parts(h) for h in hs)
        assert k % 2 == 0
        b += t(xs[q] + q * u / 2, y, f'{k} шт.', PC[q], 16, weight=600)
    return fig(svg(320, 148, b, maxw=350), 'Кучки 1, 4, 5. В каждом столбце бруски стоят парами или их нет совсем.')


def v_perestroyka():
    need('Из кучки 4 получилась кучка 1')
    a, b1 = (2, 3, 4), (2, 3, 1)
    b, xs, u = brick_table(a, 12)
    y = 12 + 3 * 36
    for q in (4, 2, 1):
        k = sum(q in parts(h) for h in a)
        b += t(xs[q] + q * u / 2, y + 18, f'{k} шт.', RED if k % 2 else GREEN, 16, weight=600)
    y2 = y + 58
    b2, _, _ = brick_table(b1, y2)
    b += arrow_defs_p('ig5p', [BLUE]) + arr(30, y + 6, 30, y2 - 10, BLUE, 'ig5p0') + t(48, y + 42, 'кучка 4 → 1', BLUE, 16, anchor='start') + b2
    for q in (4, 2, 1):
        k = sum(q in parts(h) for h in b1)
        assert k % 2 == 0
        b += t(xs[q] + q * u / 2, y2 + 3 * 36 + 18, f'{k} шт.', GREEN, 16, weight=600)
    return fig(svg(320, y2 + 138, b, maxw=350), 'Вверху красным отмечены части без пары. Убираем три камешка из нижней кучки. Вместо четвёрки осталась единица, и у каждой части есть пара.')


# ——— глава 6 ———

def v_misere():
    need('Всё сдвинулось на одну клетку')
    a, m = solver(heap((1, 2, 3))), solver(heap((1, 2, 3)), end=True)
    c, x0 = 42, 12
    assert all(a(k) == m(k + 1) for k in range(50))
    b = [t(x0, 20, 'последний выигрывает', MUTED, 16, anchor='start'), strip(x0, 30, c, a, 10),
         t(x0, 124, 'последний проигрывает', MUTED, 16, anchor='start'), strip(x0, 134, c, m, 10)]
    return fig(svg(444, 204, ''.join(b), maxw=460), 'У нуля в нижней строке плюс. Каждый знак верхней строки сдвинулся на место вправо. Сравни 0 вверху и 1 внизу, затем 1 вверху и 2 внизу.')


def v_period():
    need('Семь знаков `− + − + + + +` повторились')
    w, c = solver(heap((1, 3, 4))), 31
    b = [strip(6, 40, c, w, 14)]
    for k in (0, 7):
        b.append(brace(6 + k * c + 2, 6 + (k + 7) * c - 2, 34, 'по 7 знаков', col=GOLD, size=16))
    return fig(svg(446, 104, ''.join(b), maxw=460), 'В обеих семёрках минусы стоят на первом и третьем местах. Чтобы предсказать, что будет дальше, разберём, откуда берётся каждый новый знак.')


def v_shift():
    """Совпавшие четвёрки без пропусков определяют следующую клетку."""
    need('Для 4 смотрим на 3, 1 и 0.', 'Для 11 смотрим на 10, 8 и 7.')
    w, c, x0 = solver(heap((1, 3, 4))), 44, 44
    b = []
    for offset, y in ((0, 14), (7, 108)):
        for i in range(7):
            k, x = offset + i, x0 + i * c
            assert w(k) == w(i)
            b.append(t(x + c / 2, y + c + 23, k))
            if i < 4:
                b.append(cell(x, y, c, w(k)))
            else:
                b.append(box(x, y, c, c, GREY, .06, 1))
                b.append(g('fi', .65 + (i - 4) * 1.8, cell(x, y, c, w(k))))
        frame = rect(x0 - 3, y - 3, 4 * c + 6, c + 6, 'none', GOLD, 3, 4)
        for j, delay in enumerate((0, 1.4, 3.2)):
            shifted = f'<g transform="translate({j * c} 0)">{frame}</g>'
            if j < 2:
                shifted = g('fo', delay + 1.15, shifted)
            b.append(g('fi', delay, shifted) if j else shifted)
    return fig(svg(396, 187, ''.join(b), maxw=414),
               'В обеих рамках одинаковые знаки. Поэтому и справа от рамок появятся одинаковые знаки. Сдвигаем обе рамки на клетку и повторяем.', fx=True)


FIGS = {
    'За один ход из одного куска получаются два': v_marki,
    'это числа, которые делятся на 3.': v_polosa,
    'Остаток 2, поэтому 17 — это +': v_troiki,
    '4, 10, 16, 22, 28, 34, 40': v_sorok,
    '5 | +  +  +  +  +  +': v_korol,
    '5 | +  +  +  −  +  +': v_ferz,
    'После каждого его хода ряд симметричен': v_lampy,
    'Ответить нельзя, стратегия сломалась': v_stul_slom,
    'Возвращаемся к 6 стульям': v_stul_kray,
    'Здесь Первый берёт 3 камешка': v_nim2,
    'Каждая часть встречается чётное число раз!': v_sekret,
    'Осталось 1, 2, 3. Это минус!': v_perestroyka,
    'Всё сдвинулось на одну клетку': v_misere,
    'Семь знаков': v_period,
    'Период 7 доказан.': v_shift,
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
        key = norm(anchor)
        hits = [b for b in blocks if key in b]
        assert len(hits) == 1, f'якорь «{key}» встречается в {len(hits)} блоках'
        out[key] = f()
    from opyty import dobavit
    dobavit(out, MD, 'igry')
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(FIGS), 'рисунков,', len(out) - len(FIGS), 'опытов,', sum('class="fx' in v for v in out.values()), 'анимаций →', os.path.relpath(VIS))
