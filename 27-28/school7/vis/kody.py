#!/usr/bin/env python3
"""Иллюстрации учебника «Двоичные числа и коды» (7 класс, пара 2) → math7_2_kody_uchebnik.vis.json (пишется целиком).

Числа на рисунках сверяются с текстом MD. Переходы показывают добавление гири,
поиск испорченной клетки и последовательное заполнение контрольных мест.


Запуск: python3 27-28/school7/vis/kody.py
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '26-27', 'school6', 'vis'))
import common
from common import (svg, fig, g, rect, line, dot, circle, arrow_defs_p,
                    GOLD, BLUE, GREEN, RED, VIOLET, GREY, INK, MUTED, DARK)

MDP = os.path.join(HERE, '..', 'math7_2_kody_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math7_2_kody_uchebnik.vis.json')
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


def ln(x1, y1, x2, y2, col=MUTED, sw=2, extra=''):
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, extra)


def bit(x, y, v, col=None, w=30, h=32, op=None):
    """Клетка с одним знаком: 1 — закрашена, 0 — пустая."""
    c = col or (GOLD if v == '1' else GREY)
    return box(x, y, w, h, c, op if op is not None else (0.4 if v == '1' or col else 0.1), rx=4) \
        + t(x + w / 2, y + h / 2 + 6, v, INK, 18, weight=700)


def word(x, y, w, hot=(), col=RED, step=33):
    """Слово из клеток; hot — выделенные места, счёт с 1."""
    return ''.join(bit(x + k * step, y, c, col if k + 1 in hot else None) for k, c in enumerate(w))


# ——— что такое двоичный код ———

def v_lampy():
    b = []
    for k, w in enumerate(('00', '01', '10', '11')):
        x = 12 + k * 108
        b.append(box(x, 12, 94, 74, BLUE, 0.08, rx=6, stroke=MUTED))
        for j, c in enumerate(w):
            cx = x + 28 + 38 * j
            on = c == '1'
            b += [circle(cx, 44, 13, GOLD if on else GREY, 2, GOLD if on else DARK, extra=f" fill-opacity='{0.9 if on else 0.4}'"),
                  rect(cx - 5, 59, 10, 10, GREY, 'none', 0)]
        b.append(t(x + 47, 114, w, GOLD if '1' in w else MUTED, 22, weight=700))
    return fig(svg(440, 126, ''.join(b), maxw=440), 'Сравни два средних окна. В обоих горит одна лампочка, а сигналы разные.')


# ——— глава 1 ———

def v_derevo():
    need('8 чисел: вопрос «Оно больше 4?»')
    X = lambda i: 34 + 56 * i
    b, Y = [], (30, 92, 154, 214)
    for lev in range(3):
        size = 8 >> lev
        for k in range(1 << lev):
            lo = k * size
            cx = (X(lo) + X(lo + size - 1)) / 2
            for half, col, s in ((0, VIOLET, 'нет'), (1, BLUE, 'да')):
                a = lo + half * size // 2
                nx = (X(a) + X(a + size // 2 - 1)) / 2
                b.append(ln(cx, Y[lev] + 12, nx, Y[lev + 1] - 16, col, 2))
                if lev < 2:
                    b.append(t((cx + nx) / 2 + (-24 if half == 0 else 21), (Y[lev] + Y[lev + 1]) / 2 - 5, s, col, 15))
    for lev in range(3):
        size = 8 >> lev
        for k in range(1 << lev):
            lo = k * size
            cx = (X(lo) + X(lo + size - 1)) / 2
            b += [box(cx - 24, Y[lev] - 16, 48, 30, DARK, 1, rx=8, stroke=GOLD), t(cx, Y[lev] + 5, f'> {lo + size // 2}?', GOLD, 16, weight=700)]
    for i in range(8):
        b += [circle(X(i), Y[3], 16, GREEN, 2, GREEN, extra=" fill-opacity='0.2'"), t(X(i), Y[3] + 6, i + 1, INK, 17, weight=700)]
    return fig(svg(460, 240, ''.join(b), maxw=460), 'Восемь чисел внизу — восемь разных дорожек из трёх ответов. На нижнем этаже налево тоже «нет», направо — «да».')


def v_sto():
    row_ = [100]
    while row_[-1] > 1:
        row_.append((row_[-1] + 1) // 2)
    need('| ' + ' | '.join(map(str, row_)) + ' |')
    b = []
    for k, m in enumerate(row_):
        y = 10 + 27 * k
        b += [t(36, y + 16, k, MUTED, 16), box(66, y, 3.2 * m, 20, GREEN if m == 1 else BLUE, 0.5),
              t(66 + 3.2 * m + 10, y + 16, m, GREEN if m == 1 else INK, 16, anchor='start', weight=700)]
    b.append(t(66, 246, 'слева — сколько вопросов задано', MUTED, 15, anchor='start'))
    return fig(svg(440, 256, ''.join(b), maxw=440), 'Длина полосы показывает, сколько вариантов останется при самом неудачном для нас ответе.')


# ——— глава 2 ———

def v_giri():
    need('Гиря 16 так же продолжит ряд до 31')
    c, x0, b = 24, 66, []
    for r, w in enumerate((8, 4, 2, 1)):
        b.append(t(54, 52 + r * 27, f'гиря {w}', MUTED, 15, anchor='end'))
    b.append(ln(x0 + 8 * c, 10, x0 + 8 * c, 146, INK, 2, " stroke-dasharray='5 4'"))
    left, right, top = [], [], []
    for v in range(16):
        x = x0 + v * c
        (top if v >= 8 else left).append(t(x + c / 2, 24, v, GOLD if v >= 8 else MUTED, 15))
        for r, w in enumerate((8, 4, 2, 1)):
            on = bool(v & w)
            col = (GOLD if w == 8 else BLUE) if on else GREY
            cell = box(x + 1, 34 + r * 27, c - 2, 25, col, 0.53 if on else 0.08)
            cell += t(x + c / 2, 52 + r * 27, int(on), INK if on else MUTED, 15)
            (left if v < 8 else top if w == 8 else right).append(cell)
    left += [t(x0 + 4 * c, 168, 'без гири 8', BLUE, 16)]
    top += [t(x0 + 12 * c, 168, 'то же самое и ещё 8', GOLD, 16)]
    b += left + [g('fi', .5, ''.join(right)), g('fi', 1.8, ''.join(top))]
    return fig(svg(460, 182, ''.join(b), maxw=460),
               'Сначала повторяем все наборы лёгких гирь. Теперь в новом списке включаем восьмёрку. '
               'Например, под 5 и 13 различается только верхний знак.', fx=True)


def v_45():
    need('`45 = 32 + 8 + 4 + 1 = 101101₂`')
    W, s = (32, 16, 8, 4, 2, 1), '101101'
    assert sum(w for w, c in zip(W, s) if c == '1') == 45
    b = []
    for k, (w, c) in enumerate(zip(W, s)):
        r = 16 + 3.6 * (5 - k)
        x = 42 + 74 * k
        col = GOLD if c == '1' else GREY
        b += [box(x - r, 84 - 2 * r + 10, 2 * r, 2 * r - 10, col, 0.45 if c == '1' else 0.1, rx=5),
              box(x - 6, 84 - 2 * r + 1, 12, 9, col, 0.45 if c == '1' else 0.1, rx=2),
              t(x, 84 - r + 10, w, INK if c == '1' else MUTED, 17, weight=700), t(x, 120, c, GOLD if c == '1' else MUTED, 26, weight=700)]
    b.append(ln(6, 86, 448, 86, MUTED, 1.5))
    return fig(svg(456, 132, ''.join(b), maxw=456), 'Выбор каждой гири читается по знаку под ней. У пропущенных гирь 16 и 2 внизу стоят нули.')


# ——— глава 3 ———

def v_kartochki():
    need('`8 + 4 + 1 = 13`', '`1101₂`')
    b, c, h = [], 48, 30
    for k, w in enumerate((1, 2, 4, 8)):
        x, y = 12 + (k % 2) * 220, 10 + (k // 2) * 98
        nums = [m for m in range(1, 16) if m & w]
        on = 13 in nums
        b.append(box(x - 4, y - 4, 4 * c + 8, 2 * h + 14, GREEN if on else GREY, 0.08, 2, 8, stroke=GREEN if on else GREY))
        for i, m in enumerate(nums):
            cx, cy = x + (i % 4 + .5) * c, y + (i // 4) * h + 22
            if i == 0 or m == 13:
                b.append(box(cx - 17, cy - 19, 34, 26, GOLD if i == 0 else GREEN, 0.35, rx=5))
            b.append(t(cx, cy, m, INK if i == 0 or m == 13 else MUTED, 17, weight=700 if i == 0 or m == 13 else None))
    return fig(svg(436, 192, ''.join(b), maxw=440), 'Число 13 есть на трёх карточках в зелёных рамках. Золотые углы у них — 1, 4 и 8.')


# ——— глава 4 ———

CODE = {'В': '0', 'Л': '10', 'П': '110', 'С': '111'}


def v_derevo_koda():
    need('| новый код | 0 | 10 | 110 | 111 |')
    b, x, y = [], 70, 26
    b.append(dot(x, y, 6, INK))
    col = {'0': VIOLET, '1': BLUE}
    prev = ''
    for depth, (cmd, w) in enumerate((('В', '0'), ('Л', '10'), ('П', '110'))):
        assert CODE[cmd] == w
        nx, ny = x + 88, y + 56
        b += [ln(x, y, x - 34, y + 46, col['0'], 2.5), t(x - 34, y + 22, 0, col['0'], 17, weight=700),
              ln(x, y, nx, ny, col['1'], 2.5), t(x + 54, y + 20, 1, col['1'], 17, weight=700),
              circle(x - 34, y + 60, 17, GREEN, 2, GREEN, extra=" fill-opacity='0.2'"), t(x - 34, y + 66, cmd, INK, 18, weight=700),
              t(x - 34, y + 98, w, GREEN, 17, weight=700)]
        x, y = nx, ny
        if depth < 2:
            b.append(dot(x, y, 6, INK))
    b += [circle(x + 8, y + 10, 17, GREEN, 2, GREEN, extra=" fill-opacity='0.2'"), t(x + 8, y + 16, 'С', INK, 18, weight=700),
          t(x + 8, y + 48, CODE['С'], GREEN, 17, weight=700)]
    return fig(svg(400, 262, ''.join(b), maxw=400), 'Попробуй прочитать 110. Две единицы ведут вправо, ноль — влево, к команде П. '
               'У каждой команды ветка кончается. Следующий знак читай опять с верхней точки.')


# ——— глава 5 ———

def v_bit():
    need('Выходит `111`, `001`, `010`')
    b = [arrow_defs_p('k5b', [RED, GREEN])]
    b += [word(24, 78, '011'), t(72, 138, 'послали', MUTED, 16), t(72, 160, '2 единицы', GREEN, 16)]
    for k in range(3):
        w = ''.join(('1' if c == '0' else '0') if i == k else c for i, c in enumerate('011'))
        y = 14 + 64 * k
        n = w.count('1')
        assert n % 2
        b += [ln(134, 94, 196, y + 16, RED, 2, " marker-end='url(#k5b0)'"), word(212, y, w, (k + 1,)),
              t(324, y + 22, '3 единицы' if n == 3 else '1 единица', RED, 16, anchor='start', weight=700)]
    return fig(svg(430, 186, ''.join(b), maxw=430), 'Красным выделен испорченный знак. В верхней строчке единица прибавилась, в двух других — пропала.')


# ——— глава 6 ———

def md_table(k):
    """k-я таблица главы 6 из самого MD, без подписей."""
    ch = MD.split('## Глава 6')[1].split('## Глава 7')[0]
    rows = [[c.strip(' *') for c in l.strip('|').split('|')][1:] for l in ch.split('\n')
            if l.startswith('|') and re.search(r'[01]', l) and not re.search(r'[2-9] \|\s*(контроль|5 \|)$|\| 1 \| 2 \| 3', l)]
    return [[int(v) for v in r] for r in rows[5 * k:5 * k + 5]]


def table(x0, y0, T, c=36, bad=(), rows=(), cols=(), alt=()):
    n, b = len(T), []
    for i in rows:
        b.append(box(x0 - 4, y0 + (i - 1) * c, n * c + 8, c, RED, 0.2, 0))
    for j in cols:
        b.append(box(x0 + (j - 1) * c, y0 - 4, c, n * c + 8, RED, 0.2, 0))
    for i in range(n):
        for j in range(n):
            ctl = i == n - 1 or j == n - 1
            p = (i + 1, j + 1)
            col = RED if p in bad else VIOLET if p in alt else BLUE if ctl else GOLD
            b += [box(x0 + j * c + 2, y0 + i * c + 2, c - 4, c - 4, col, 0.55 if p in bad or p in alt else 0.4 if T[i][j] else 0.05, rx=3),
                  t(x0 + (j + .5) * c, y0 + (i + .5) * c + 6, T[i][j], INK, 17, weight=700)]
    return ''.join(b)


def odd(T):
    return [i + 1 for i, r in enumerate(T) if sum(r) % 2], [j + 1 for j, q in enumerate(zip(*T)) if sum(q) % 2]


def v_tab2():
    T = md_table(1)
    assert odd(T) == ([3], [5])
    need('2, 4, 1, 2, 0', '2, 2, 2, 2, 1')
    x, y, c = 22, 22, 36
    rows = box(x - 4, y + 2*c, c*5 + 8, c, RED, .23, 0)
    cols = box(x + 4*c, y - 4, c, c*5 + 8, RED, .23, 0)
    for i, (r, q) in enumerate(zip(T, zip(*T))):
        rows += t(x + c*5 + 16, y + c*(i+.5) + 6, sum(r), RED if sum(r)%2 else MUTED, 17, weight=700)
        cols += t(x + c*(i+.5), y + c*5 + 24, sum(q), RED if sum(q)%2 else MUTED, 17, weight=700)
    rows += t(241, 70, 'Нечётная строка 3', RED, 16, anchor='start')
    cols += t(241, 103, 'Нечётный столбец 5', RED, 16, anchor='start')
    hot = box(x + 4*c + 1, y + 2*c + 1, c-2, c-2, RED, .07, 3, 5)
    hot += t(241, 157, 'Восстановим знак', GREEN, 16, anchor='start')
    hot += t(241, 190, '0 → 1', GREEN, 23, anchor='start', weight=700)
    b = g('fi', .45, rows) + g('fi', 1.7, cols) + table(x, y, T, c) + g('fi', 3.1, hot)
    return fig(svg(420, 240, b, maxw=420),
               'Справа считаем единицы в строках, снизу — в столбцах. '
               'На пересечении двух красных полос попалась контрольная клетка.', fx=True)


def v_tab3():
    """Одна и та же пришедшая таблица дважды; красным — две пары клеток, каждая из которых объясняет её."""
    T = md_table(0)
    one, two = {(1, 2), (3, 4)}, {(1, 4), (3, 2)}
    flip = lambda M, p: [[v ^ ((i + 1, j + 1) in p) for j, v in enumerate(r)] for i, r in enumerate(M)]
    F = flip(T, one)
    assert odd(F) == ([1, 3], [2, 4]) and odd(flip(F, one)) == odd(flip(F, two)) == ([], [])
    b = ''
    for k, p in enumerate((one, two)):
        b += table(14 + 226 * k, 14, F, c=38, bad=p, rows=[1, 3], cols=[2, 4])
    b += t(109, 230, 'испорчены эти?', RED, 16) + t(335, 230, 'или эти?', RED, 16)
    return fig(svg(446, 242, b, maxw=450), 'Слева и справа одна и та же пришедшая таблица. Переверни красную пару клеток на любом из рисунков — и все строки и столбцы станут чётными.')


# ——— глава 7 ———

def v_kub():
    need('Каждое из восьми слов ближе либо к `000`, либо к `111`')
    s, d = 150, (92, -54)
    P = {}
    for v in range(8):
        w = f'{v:03b}'
        a, b_, c = map(int, w)
        P[w] = (60 + a * s + b_ * d[0], 236 - c * 132 + b_ * d[1])
    b = []
    for w, p in P.items():
        for i in range(3):
            if w[i] == '0':
                u = w[:i] + '1' + w[i + 1:]
                same = (w.count('1') >= 2) == (u.count('1') >= 2)
                col = MUTED if not same else (GOLD if u.count('1') < 2 else BLUE)
                b.append(ln(*p, *P[u], col, 3.5 if same else 1.5, '' if same else " stroke-dasharray='5 5'"))
    for w, p in P.items():
        k = w.count('1')
        col = GOLD if k < 2 else BLUE
        main = k in (0, 3)
        b += [box(p[0] - 26, p[1] - 16, 52, 32, DARK, 1, 3 if main else 1.5, 8, stroke=col),
              t(p[0], p[1] + 6, w, col if main else INK, 18, weight=700 if main else None)]
    return fig(svg(362, 270, ''.join(b), maxw=400), 'Вдоль каждого ребра меняется один знак. Если ошибок не больше одной, '
               'слова в золотых рамках читаем как 000, в синих — как 111.')


def v_shagi():
    need('до чужого слова осталось не меньше 2', 'Может выйти поровну, 2 и 2', 'до чужого не меньше 3')
    b = []
    for r, (d, m) in enumerate(((3, 1), (3, 2), (4, 2), (5, 2))):
        y, x0, st = 40 + 76 * r, 80, 50
        b += [t(30, y + 6, f'd = {d}', INK, 16), ln(x0, y, x0 + d * st, y, MUTED, 1.5)]
        for k in range(d + 1):
            b.append(dot(x0 + k * st, y, 10 if k in (0, d) else 5, GOLD if k == 0 else BLUE if k == d else MUTED))
        res, col = ('верно', GREEN) if m < d - m else ('ошибётся', RED) if m > d - m else ('поровну', RED)
        b += [circle(x0 + m * st, y, 13, col, 3),
              t(x0 + m * st / 2, y - 18, m, GOLD, 17, weight=700), t(x0 + (m + d) * st / 2, y - 18, d - m, BLUE, 17, weight=700),
              t(x0, y + 30, 'послали', GOLD, 15), t(x0 + d * st, y + 30, 'чужое', BLUE, 15),
              t(360, y + 6, res, col, 16, anchor='start', weight=700)]
    return fig(svg(446, 312, ''.join(b), maxw=450),
               'Слева посланное слово, справа ближайшее к нему другое слово кода. На рисунке показан самый опасный случай, '
               'когда каждый шаг приближает нас к правому слову. '
               'Кружком отмечено то, что пришло. Сравни расстояния до обоих концов.')


# ——— глава 8 ———

IN = {1: 'ABC', 2: 'AB', 3: 'AC', 4: 'BC', 5: 'A', 6: 'B', 7: 'C'}
CEN = {'A': (150, 100), 'B': (240, 100), 'C': (195, 178)}
RAD = 78
COL = {'A': GOLD, 'B': BLUE, 'C': VIOLET}
POS = {1: (195, 126), 2: (195, 76), 3: (147, 154), 4: (243, 154), 5: (108, 82), 6: (282, 82), 7: (195, 222)}


def check_pos():
    for p, (x, y) in POS.items():
        for c, (cx, cy) in CEN.items():
            inside = math.hypot(x - cx, y - cy) < RAD
            assert inside == (c in IN[p]), (p, c)


def krugi(dx=0, bad='', text=lambda p: str(p), hot=()):
    check_pos()
    b = []
    for c, (x, y) in CEN.items():
        col = RED if c in bad else COL[c]
        b.append(circle(x + dx, y, RAD, col, 4 if c in bad else 2.5, col, extra=f" fill-opacity='{0.16 if c in bad else 0.1}'"))
    for c, (x, y) in (('A', (72, 38)), ('B', (318, 38)), ('C', (284, 236))):
        b.append(t(x + dx, y, c, RED if c in bad else COL[c], 22, weight=700))
    for p, (x, y) in POS.items():
        if p in hot:
            b.append(circle(x + dx, y - 1, 17, GREEN, 2.5))
        b.append(t(x + dx, y + 6, text(p), INK, 20, weight=700))
    return ''.join(b)


def v_krugi():
    need('| в каких кругах лежит | A, B, C | A, B | A, C | B, C | только A | только B | только C |')
    return fig(svg(390, 270, krugi(), maxw=400), 'Внутри кругов пока только номера мест. Сравни места 1 и 2. Оба лежат в A и B, а в C попало только место 1.')


def v_kod():
    need('`1011 → 1011001`')
    w = '1011001'
    assert all(sum(w[p - 1] == '1' for p in IN if c in IN[p]) % 2 == 0 for c in 'ABC')
    b = krugi(text=lambda p: w[p - 1] if p <= 4 else '')
    for i, p in enumerate((5, 6, 7)):
        x, y = POS[p]
        name = IN[p]
        count = sum(w[q-1] == '1' for q in range(1, 5) if name in IN[q])
        assert str(count % 2) == w[p-1]
        step = box(x - 15, y - 16, 30, 32, GREEN, 0.15, 2, 5)
        step += t(x, y + 6, w[p-1], GREEN, 20, weight=700)
        step += t(342, 102 + i*38, name, COL[name], 19, weight=700)
        step += t(358, 102 + i*38, f'{count} + {w[p-1]} = {count+int(w[p-1])}',
                  INK, 17, anchor='start')
        b += g('fi', .6 + 1.25*i, step)
    return fig(svg(454, 270, b, maxw=454),
               'Сперва поставим четыре знака сообщения. Затем в каждом круге посчитаем единицы '
               'и добавим свой контрольный знак. Получится 2, 2 и 4 единицы.', fx=True)


def v_oshibka():
    need('`0100011 → 0110011`')
    w = '0100011'
    bad = ''.join(c for c in 'ABC' if sum(w[p - 1] == '1' for p in IN if c in IN[p]) % 2)
    assert bad == 'AC' == IN[3]
    return fig(svg(390, 270, krugi(bad=bad, text=lambda p: w[p - 1], hot=(3,)), maxw=400),
               'Красные круги нечётны. В обоих красных, но не в синем, лежит только обведённое место.')


def v_semerki():
    need('`16 · 7 = 112`', '`2⁶ = 64`')
    b, y0 = [], 26
    k = 2.9
    b += [box(14, y0, 112 * k, 26, RED, 0.35), box(14, y0 + 56, 64 * k, 26, GREEN, 0.35)]
    for i in range(1, 16):
        b.append(ln(14 + 7 * i * k, y0, 14 + 7 * i * k, y0 + 26, RED, 1.2))
    b += [t(14, y0 - 8, 'нужно 16 семёрок', RED, 16, anchor='start'), t(14 + 112 * k + 10, y0 + 19, 112, RED, 18, anchor='start', weight=700),
          t(14, y0 + 48, 'есть слов из 6 знаков', GREEN, 16, anchor='start'), t(14 + 64 * k + 10, y0 + 75, 64, GREEN, 18, anchor='start', weight=700)]
    return fig(svg(400, 118, ''.join(b), maxw=410), 'Одна клеточка верхней полосы — семь слов, занятых одним сообщением.')


FIGS = {
    'Рисовать лампочки долго': v_lampy,
    'За k вопросов «да или нет» можно найти загаданное': v_derevo,
    'Самое позднее после седьмого вопроса': v_sto,
    'Вместе выходят все числа от 0 до 15': v_giri,
    '=45 = 32 + 8 + 4 + 1 = 101101₂': v_45,
    '=8 + 4 + 1 = 13': v_kartochki,
    'Читаем знаки слева направо и останавливаемся': v_derevo_koda,
    'Выходит 111, 001, 010': v_bit,
    'Перекрёсток — строка 3, столбец 5': v_tab2,
    'Пусть испорчены клетки «строка 1, столбец 2»': v_tab3,
    'Каждое из восьми слов ближе либо': v_kub,
    'Чтобы исправлять до двух ошибок, хватит d = 5': v_shagi,
    'Внутри кругов получается 7 частей': v_krugi,
    '=1011 → 1011001': v_kod,
    'Ошибка лежит в A и в C, но не в B': v_oshibka,
    '=2⁶ = 64': v_semerki,
}


if __name__ == '__main__':
    import importlib.util
    spec = importlib.util.spec_from_file_location('m2h', os.path.join(HERE, '..', '..', '..', 'tools', 'md2html.py'))
    m2h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ['x']
    sys.dont_write_bytecode = True
    spec.loader.exec_module(m2h)
    sys.argv = argv
    _, _, chapters, _ = m2h.split_chapters(MD)
    blocks = [norm(v) for c in chapters for _, v in c['blocks']]
    out = {}
    for anchor, f in FIGS.items():
        a = anchor.lstrip('=')
        hits = [b for b in blocks if (b == a if anchor[0] == '=' else a in b)]
        assert len(hits) == 1, f'якорь «{anchor}» встречается в {len(hits)} блоках'
        out[anchor] = f()
    from opyty7 import dobavit
    dobavit(out, MD, 'kody')
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(FIGS), 'рисунков и', len(out) - len(FIGS), 'опытов →', os.path.relpath(VIS))
