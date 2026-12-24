#!/usr/bin/env python3
"""Иллюстрации учебника «Шифры» (7 класс) → math7_1_shifry_uchebnik.vis.json (пишется целиком).

Шифровки и числа на рисунках вычисляются здесь и сверяются через need с текстом MD.
Движение одно: внутренний круг алфавита поворачивается на 3 буквы (v_koleso).
Запуск: python3 27-28/school7/vis/shifry.py
"""
import json, math, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '26-27', 'school6', 'vis'))
import common
from common import svg, fig, rect, line, path, dot, circle, turn, arrow_defs_p, GOLD, BLUE, GREEN, RED, VIOLET, CYAN, GREY, INK, MUTED, DARK

MD = open(os.path.join(HERE, '..', 'math7_1_shifry_uchebnik.md')).read()
VIS = os.path.join(HERE, '..', 'math7_1_shifry_uchebnik.vis.json')
AB = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
N = {c: i for i, c in enumerate(AB)}


def t(x, y, s, fill=MUTED, size=16, *a, **k):
    return common.t(round(x, 1), round(y, 1), s, fill, max(size, 14), *a, **k)


def norm(s): return re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()


def need(*ss):
    for s in ss: assert s in MD, f'нет в MD: {s!r}'


def box(x, y, w, h, col, op=0.25, sw=1.5, rx=5):
    return rect(round(x, 1), round(y, 1), round(w, 1), round(h, 1), col, col, sw, rx, extra=f" fill-opacity='{op}'")


def arr(x1, y1, x2, y2, col, mid, sw=2, dash=''):
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, f" marker-end='url(#{mid})'" + (f" stroke-dasharray='{dash}'" if dash else ''))


def vig(s, key): return ''.join(AB[(N[c] + N[key[i % len(key)]]) % 33] for i, c in enumerate(s))


def lock(x, y, col, s=1):
    return (f"<path d='M{x - 6 * s} {y} v{-7 * s} a{6 * s} {6 * s} 0 0 1 {12 * s} 0 v{7 * s}' fill='none' stroke='{col}' stroke-width='{2.5 * s}'/>"
            + rect(x - 10 * s, y, 20 * s, 15 * s, col, col, 1, 3))


def v_slova():
    need('`ЛПУ`')
    b = [arrow_defs_p('sh0', [BLUE, GREEN])]
    b += [box(8, 40, 96, 44, BLUE), t(56, 69, 'КОТ', INK, 22, weight=700), box(172, 40, 96, 44, GOLD), t(220, 69, 'ЛПУ', INK, 22, weight=700),
          box(336, 40, 96, 44, GREEN), t(384, 69, 'КОТ', INK, 22, weight=700),
          arr(108, 62, 164, 62, BLUE, 'sh00'), arr(272, 62, 328, 62, GREEN, 'sh01'),
          t(136, 50, '+1', BLUE, 17), t(300, 50, '−1', GREEN, 17),
          t(56, 26, 'Рита'), t(220, 26, 'Флинт'), t(384, 26, 'Боря'), t(220, 108, 'видит только это', GOLD, 15)]
    return fig(svg(440, 118, ''.join(b), maxw=440), 'Ключ стоит на обеих стрелках, но не попадает в шифровку.')


def v_koleso():
    need('| шифровка | ЛПУ | МРФ | НСХ | ОТЦ | ПУЧ |')
    cx = cy = 200
    def ring(r, col, size, hl):
        s = ''
        for i, c in enumerate(AB):
            a = math.radians(-90 + i * 360 / 33)
            s += t(cx + r * math.cos(a), cy + r * math.sin(a) + size * .35, c, GOLD if c in hl else col, size, weight=700 if c in hl else None)
        return s
    b = [circle(cx, cy, 190, '#2c394c', 1.5), circle(cx, cy, 158, '#2c394c', 1.5), circle(cx, cy, 126, '#2c394c', 1.5),
         ring(174, INK, 17, 'КОТ'), turn((cx, cy), -3 * 360 / 33, ring(142, MUTED, 15, 'НСХ'), 2.5),
         t(cx, 190, 'ключ 3', GOLD, 20, weight=700), t(cx, 216, 'К → Н', INK, 17), t(cx, 238, 'О → С', INK, 17), t(cx, 260, 'Т → Х', INK, 17)]
    return fig(svg(400, 400, ''.join(b), maxw=400), 'Снаружи открытый текст, внутри шифровка. Все буквы едут вместе: поворот у круга один.', fx=True)


def v_krug():
    need('| номер + 15 | 31 | 32 | 33 | 34 |')
    x0, w, b = 14, 42, [arrow_defs_p('sh2', [BLUE])]
    seq = [30, 31, 32, 33, 34, 35, 36, 37, 38]
    for k, v in enumerate(seq):
        x = x0 + k * w + (12 if v > 32 else 0)
        col = VIOLET if v <= 32 else GREEN
        b += [box(x, 40, w - 4, 38, col, .2), t(x + w / 2 - 2, 66, AB[v % 33], INK, 20, weight=700), t(x + w / 2 - 2, 30, v, MUTED, 15),
              t(x + w / 2 - 2, 100, v % 33, col, 17, weight=700)]
    xx = x0 + 3 * w + 4
    b += [line(xx, 14, xx, 108, RED, 2, " stroke-dasharray='5 4'")]
    return fig(svg(410, 112, ''.join(b), maxw=430), 'На красной черте кончается круг. Сверху номер по счёту, снизу остаток от деления на 33.')


def v_fakt():
    need('`3 · 2 · 1 = 3! = 6`')
    b, lx = [], [40, 160, 290, 400]
    b += [t(160, 20, 'А', BLUE), t(290, 20, 'Б', BLUE), t(400, 20, 'В', BLUE), dot(40, 150, 5, INK)]
    for i, a in enumerate('АБВ'):
        ya = 70 + 80 * i
        b += [line(46, 150, 144, ya, GREY, 1.5), circle(160, ya, 15, GOLD, 2), t(160, ya + 6, a, INK, 17)]
        for j, c in enumerate(x for x in 'АБВ' if x != a):
            yb = ya - 19 + 38 * j
            d = next(x for x in 'АБВ' if x not in (a, c))
            b += [line(176, ya, 275, yb, GREY, 1.5), circle(290, yb, 15, GOLD, 2), t(290, yb + 6, c, INK, 17),
                  line(306, yb, 385, yb, GREY, 1.5), circle(400, yb, 15, GOLD, 2), t(400, yb + 6, d, INK, 17)]
    return fig(svg(430, 272, ''.join(b), maxw=430), 'Каждый путь слева направо — один ключ: на что заменяются А, Б и В.')


def zapiska():
    p = re.search(r'^ОН ПРИШЁЛ НОЧЬЮ.*$', MD, re.M).group(0)
    p = re.sub(r'[^А-ЯЁ]', '', p)
    a, z = MD.index('`ДГ КПЬВНЮ'), MD.index('Что в ней написано')
    c = re.sub(r'[^А-ЯЁ]', '', MD[a:z].split('Что')[0])
    assert len(c) == len(p) == 147
    return c, p


def bars(cnt, y0, x0, k, colr, hl=(), n=16):
    b = ''
    for i, (c, v) in enumerate(cnt.most_common(n)):
        x = x0 + i * 25
        b += box(x, y0 - v * k, 19, v * k, GOLD if c in hl else colr, .55, 1, 2) + t(x + 9.5, y0 + 19, c, INK, 15) + t(x + 9.5, y0 - v * k - 5, v, MUTED, 14)
    return b


def v_chastoty():
    c, p = zapiska()
    cnt = Counter(c)
    assert cnt['Д'] == 16
    b = bars(cnt, 170, 14, 8, BLUE, 'Д') + t(300, 30, 'буквы шифровки по убыванию', MUTED, 15)
    return fig(svg(420, 200, b, maxw=440), 'Первая буква выделяется, а у соседних столбиков высота почти одна: порядок между ними ненадёжен.')


def v_shagi():
    c, p = zapiska()
    d = dict(zip(c, p))
    word = 'ДЖБУЮЬЖЦ'
    b, steps = [], [('Д = О', 'Д'), ('+ Г, У, Ь, Ё', 'ДГУЬЁ'), ('+ Ж, Б, Ю, Ц', 'ДГУЬЁЖБЮЦ')]
    for i, ch in enumerate(word):
        b += [t(160 + 32 * i, 26, ch, MUTED, 19)]
    for r, (name, kn) in enumerate(steps):
        y = 44 + r * 42
        b.append(t(8, y + 24, name, MUTED, 15, anchor='start'))
        for i, ch in enumerate(word):
            on = ch in kn
            b += [box(145 + 32 * i, y, 29, 34, GREEN if on else GREY, .3 if on else .08, 1.2), t(159.5 + 32 * i, y + 24, d[ch] if on else '·', INK if on else MUTED, 19, weight=700)]
    assert ''.join(d[x] for x in word) == 'ОСТАЛИСЬ'
    return fig(svg(410, 172, ''.join(b), maxw=430), 'Каждая верная догадка открывает буквы сразу во всех словах, где они есть.')


def v_viz():
    W, K = 'ОБОРОНОСПОСОБНОСТЬ', 'ЛЕС'
    V = vig(W, K)
    need('| шифровка | ' + ' | '.join(V) + ' |')
    col, b = dict(zip(K, (BLUE, VIOLET, CYAN))), []
    for i, c in enumerate(W[:12]):
        x, k = 14 + 34 * i, K[i % 3]
        o = c == 'О'
        b += [t(x + 15, 28, c, GOLD if o else MUTED, 20, weight=700 if o else None), box(x, 40, 30, 30, col[k], .3), t(x + 15, 61, k, INK, 17),
              t(x + 15, 98, V[i], GOLD if o else MUTED, 20, weight=700 if o else None)]
    return fig(svg(430, 110, ''.join(b), maxw=440), 'Начало слова. Цвет — буква ключа: под разными цветами одинаковая О даёт разные буквы.')


def v_pik():
    c, p = zapiska()
    a, v = Counter(c), Counter(vig(p, 'ЛЕС'))
    assert max(a.values()) == 16 and max(v.values()) == 9
    need('встретится только 9 раз')
    b = t(210, 20, 'шифр замены', BLUE, 16) + bars(a, 150, 14, 7, BLUE) + t(210, 200, 'шифр Виженера, ключ ЛЕС', VIOLET, 16) + bars(v, 300, 14, 7, VIOLET)
    return fig(svg(420, 326, b, maxw=440), 'Одна и та же записка. Внизу вершины нет: по количествам букву О не найти.')


def v_povtor():
    W = 'КОТПРИВЁЗКОТАККОТУ'
    V = vig(W, 'РОЙ')
    need('`' + V + '`')
    b = []
    for i, c in enumerate(W):
        x, on = 8 + 24 * i, W[i // 1] and any(W.startswith('КОТ', s) and s <= i < s + 3 for s in range(18))
        same = i < 3 or 9 <= i < 12
        co = GREEN if same else RED if on else MUTED
        b += [t(x + 11, 24, c, co, 17, weight=700 if on else None), box(x, 34, 22, 26, (BLUE, VIOLET, CYAN)[i % 3], .3, 1, 3), t(x + 11, 53, 'РОЙ'[i % 3], INK, 15),
              t(x + 11, 82, V[i], co, 17, weight=700 if on else None)]
    x1, x2 = 8, 8 + 24 * 9
    b += [line(x1, 100, x2, 100, GREEN, 2), line(x1, 94, x1, 106, GREEN, 2), line(x2, 94, x2, 106, GREEN, 2), t((x1 + x2) / 2, 120, '9 букв = 3 ключа', GREEN, 15)]
    return fig(svg(446, 128, ''.join(b), maxw=460), 'Зелёные КОТ стоят под одинаковыми цветами ключа, красный — под другими.')


def v_bloknot():
    b = []
    need('ключ `ЗКФР` даёт `СЛОН`', 'ключ `ОКГЪ` даёт `КЛАД`')
    b = [arrow_defs_p('sh4b', [BLUE, VIOLET]), box(20, 74, 110, 44, GOLD), t(75, 103, 'ЩЦГЮ', INK, 22, weight=700)]
    for k, (key, w, col) in enumerate((('ЗКФР', 'СЛОН', BLUE), ('ОКГЪ', 'КЛАД', VIOLET))):
        assert vig(w, key) == 'ЩЦГЮ'
        y = 48 + 96 * k
        b += [arr(136, 96, 290, y, col, f'sh4b{k}'), box(300, y - 22, 110, 44, col), t(355, y + 7, w, INK, 22, weight=700),
              t(205, y + (2 if k == 0 else 14), key, col, 17)]
    return fig(svg(424, 176, ''.join(b), maxw=430), 'Флинт может получить любое слово, поэтому не узнаёт ничего.')


def v_skleyka():
    need('`13 · 3 = 39 = 33 + 6`')
    b = [arrow_defs_p('sh5s', [RED, GREEN]), t(105, 22, 'ключ 3', RED, 17), t(325, 22, 'ключ 2', GREEN, 17)]
    for k, c in enumerate('ВМЧ'):
        y = 56 + 50 * k
        a = AB[N[c] * 3 % 33]
        assert a == 'Ё'
        z = AB[N[c] * 2 % 33]
        b += [t(36, y + 7, c, INK, 22, weight=700), arr(54, y, 150, 106 + (k - 1) * 9, RED, 'sh5s0'), t(256, y + 7, c, INK, 22, weight=700), arr(274, y, 368, y, GREEN, 'sh5s1'), t(392, y + 7, z, GREEN, 22, weight=700)]
    b.append(t(174, 114, 'Ё', RED, 26, weight=700))
    return fig(svg(420, 180, ''.join(b), maxw=430), 'Слева от буквы Ё назад ведут три дороги, и выбрать нельзя. Справа дорога у каждой буквы своя.')


def v_obratnyi():
    need('| `17y` | 408 | 306 | 51 | 0 |')
    b = [arrow_defs_p('sh5o', [BLUE, GREEN])]
    for k, c in enumerate('ЛИС'):
        y, m = 40 + 52 * k, N[c] * 2 % 33
        assert m * 17 % 33 == N[c]
        b += [box(10, y - 20, 84, 40, BLUE, .2), t(52, y + 7, f'{c} {N[c]}', INK, 19, weight=700), box(178, y - 20, 84, 40, GOLD, .2), t(220, y + 7, f'{AB[m]} {m}', INK, 19, weight=700),
              box(346, y - 20, 84, 40, GREEN, .2), t(388, y + 7, f'{c} {N[c]}', INK, 19, weight=700),
              arr(98, y, 170, y, BLUE, 'sh5o0'), arr(266, y, 338, y, GREEN, 'sh5o1'), t(134, y - 8, '· 2', BLUE, 16), t(302, y - 8, '· 17', GREEN, 16)]
    return fig(svg(440, 172, ''.join(b), maxw=440), 'Вместе две стрелки умножают на 34, а 34 действует как 1.')


def v_sunduk():
    need('Рита снимает свой замок. Сундук всё ещё заперт Бориным')
    b = [arrow_defs_p('sh6s', [MUTED])]
    rows = [((BLUE,), 1), ((BLUE, GREEN), -1), ((GREEN,), 1)]
    b += [t(44, 22, 'Рита', BLUE, 17), t(396, 22, 'Боря', GREEN, 17)]
    for k, (ls, dr) in enumerate(rows):
        y = 42 + 74 * k
        b += [box(170, y, 100, 52, GOLD, .18, 2, 6), line(170, y + 16, 270, y + 16, GOLD, 2)]
        for i, c in enumerate(ls):
            b.append(lock(220 + (i - (len(ls) - 1) / 2) * 34, y + 20, c))
        yy = y + 30
        b += [line(60, yy, 160, yy, MUTED, 2) + arr(280, yy, 380, yy, MUTED, 'sh6s0') if dr == 1 else line(280, yy, 380, yy, MUTED, 2) + arr(160, yy, 60, yy, MUTED, 'sh6s0'), t(20, yy + 6, k + 1, MUTED, 17)]
    return fig(svg(440, 256, ''.join(b), maxw=440), 'Три поездки сундука. Синий замок Ритин, зелёный Борин; без замка сундук не едет ни разу.')


def v_stepeni():
    P = [pow(3, e, 17) for e in range(1, 17)]
    need('| ' + ' | '.join(map(str, P[:8])) + ' |')
    x0, y0, c, b = 44, 206, 23, []
    b += [line(x0, y0, x0 + 17 * c, y0, MUTED, 1.6), line(x0, y0, x0, 14, MUTED, 1.6), t(x0 + 17 * c - 4, y0 + 34, 'n', INK, 17)]
    for v in (4, 8, 12, 16):
        b += [t(x0 + v * c, y0 + 20, v, MUTED, 14), t(x0 - 14, y0 - v * 11 + 5, v, MUTED, 14), line(x0, y0 - v * 11, x0 + 16.6 * c, y0 - v * 11, '#26303d', 1)]
    pts = [(x0 + (i + 1) * c, y0 - v * 11) for i, v in enumerate(P)]
    b.append(path(pts, GREY, 1.2, closed=False))
    b += [dot(x, y, 5, GOLD) for x, y in pts]
    b.append(t(x0 + 8, 12, 'остаток', INK, 15, anchor='start'))
    return fig(svg(446, 244, ''.join(b), maxw=446), 'По высоте точки не угадать, в какой стороне искать n.')


def v_obmen():
    need('`3⁶ mod 17 = 15`', '`3⁷ mod 17 = 11`')
    assert pow(3, 6, 17) == 15 and pow(3, 7, 17) == 11 and pow(11, 6, 17) == pow(15, 7, 17) == 8
    b = [arrow_defs_p('sh6o', [BLUE, GREEN])]
    b += [box(6, 34, 116, 186, BLUE, .08), box(158, 34, 124, 186, GOLD, .06), box(318, 34, 116, 186, GREEN, .08),
          t(64, 24, 'Рита', BLUE, 17), t(220, 24, 'слышит Флинт', GOLD, 15), t(376, 24, 'Боря', GREEN, 17),
          t(64, 62, 'секрет 6', INK, 17), t(376, 62, 'секрет 7', INK, 17), t(220, 62, '17 и 3', INK, 17),
          arr(110, 106, 308, 106, BLUE, 'sh6o0'), t(220, 98, '15', GOLD, 20, weight=700), t(60, 112, '3⁶ → 15', INK, 17),
          arr(330, 150, 132, 150, GREEN, 'sh6o1'), t(220, 142, '11', GOLD, 20, weight=700), t(380, 156, '3⁷ → 11', INK, 17),
          t(64, 200, '11⁶ → 8', GOLD, 19, weight=700), t(376, 200, '15⁷ → 8', GOLD, 19, weight=700), t(220, 200, '?', RED, 24, weight=700)]
    return fig(svg(440, 228, ''.join(b), maxw=440), 'В среднем столбце всё, что прозвучало вслух. Восьмёрки там нет.')


FIGS = {
    'Флинт ключа не знает, но прочитать хочет': v_slova,
    'Удобно представить буквы по кругу': v_koleso,
    'Это остатки от деления на 33. Вот зачем': v_krug,
    '3 · 2 · 1 = 3! = 6': v_fakt,
    'Буква Д впереди, а в русском тексте': v_chastoty,
    'Со словом ВСЕ выходит': v_shagi,
    'Семь одинаковых букв разошлись по трём': v_viz,
    'Искать среди них О бесполезно': v_pik,
    'В третий раз КОТ попал на другие буквы': v_povtor,
    'Подобрать ключ можно к любому слову': v_bloknot,
    '24 · 3 = 72 = 66 + 6': v_skleyka,
    'умножить каждый номер на 17 и взять остаток': v_obratnyi,
    'Флинт трижды держал сундук в лапах': v_sunduk,
    'Встретились все числа от 1 до 16': v_stepeni,
    'Вслух прозвучали 17, 3, 15 и 11': v_obmen,
}

if __name__ == '__main__':
    import importlib.util
    spec = importlib.util.spec_from_file_location('m2h', os.path.join(HERE, '..', '..', '..', 'tools', 'md2html.py'))
    m2h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ['x']
    spec.loader.exec_module(m2h)
    sys.argv = argv
    _, _, chapters, _ = m2h.split_chapters(MD)
    blocks = [norm(v) for c in chapters for _, v in c['blocks']]
    out = {}
    for a, f in FIGS.items():
        hits = [b for b in blocks if a in b]
        assert len(hits) == 1, f'якорь «{a}» встречается в {len(hits)} блоках'
        out[a] = f()
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(out), 'рисунков,', sum('class="fx' in v for v in out.values()), 'анимаций →', os.path.relpath(VIS))
