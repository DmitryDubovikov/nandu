"""Рисунки учебника Т4′: полоска (ряд клеток) и таблица (строки × столбцы) с номерами, числами, цветами и скобками.

Файл главы: vis/E00.py … E06.py, задачи vis/z30_1.py, z50_1.py, z70_1.py, условия vis/zO_1.py …
    from ris import *
    V = {}
    V['ключ — дословная фраза обычного абзаца'] = fig(svg(strip(['', 5, '', '', 8]), 5 * CW, CH, 'Полоска'), 'Подпись.')
    save(V, 'T4p_glava_04', 'T4p_stranica.md')      # пишет _md/T4p_glava_04.vis.json и сверяет ключи с исходником
Запуск: python3 vis/E04.py (из любой папки). Исходник — путь от папки pakety/T4p: 'T4p_stranica.md', '_md/T4p-30.md'.
Пока глава пишется в черновике, путь к черновику передаётся переменной окружения T4P_SRC; в репозитории её нет,
и скрипт сверяет ключи с исходником учебника.
Рисунок условия: только то, что дано (цвета клеток узора, данные числа, номера мест), без подсветки периода;
подсветка (hi, fill, brace) — только в рисунках решения.
"""
import json, math, os, re
GOLD, BLUE, GREEN, RED, VIOLET = '#f0a83c', '#5ba8f5', '#5fd38d', '#f2686c', '#b48cf2'
INK, DIM, LAB, MUT = '#cfdae6', '#4a5866', '#e8eef6', '#93a1b1'
BG = '#121821'
CW, CH = 10, 8          # ширина и высота клетки по умолчанию


def txt(x, y, s, col=LAB, size=4.2, w='600', anchor='middle', style=''):
    st = f" font-style='{style}'" if style else ''
    return (f"<text x='{x:.2f}' y='{y:.2f}' fill='{col}' font-size='{size}' text-anchor='{anchor}' "
            f"font-weight='{w}'{st}>{s}</text>")


def rect(x, y, w, h, fill=None, op=0.3, stroke=DIM, sw=0.4, dash=False, rx=0):
    f = f"fill='{fill}' fill-opacity='{op}'" if fill else "fill='none'"
    d = " stroke-dasharray='1.2 0.9'" if dash else ''
    return (f"<rect x='{x:.2f}' y='{y:.2f}' width='{w:.2f}' height='{h:.2f}' rx='{rx}' {f} stroke='{stroke}' "
            f"stroke-width='{sw}'{d}/>")


def cell(x, y, val='', fill=None, op=0.3, stroke=DIM, sw=0.4, col=LAB, size=None, w=CW, h=CH, dash=False):
    """Одна клетка с числом или буквой по центру. fill — цвет заливки, col — цвет текста."""
    s = rect(x, y, w, h, fill, op, stroke, sw, dash)
    if val != '' and val is not None:
        v = str(val)
        size = size or (4.4 if len(v) <= 2 else 3.6 if len(v) == 3 else 3.0)
        s += txt(x + w / 2, y + h / 2 + size * 0.36, v, col, size, '700')
    return s


def strip(vals, fills=None, cols=None, nums=True, start=1, x0=0, y0=0, w=CW, h=CH, hi=(), dash=(), dots=False):
    """Полоска: vals — содержимое клеток по порядку ('' — пустая); fills — {номер: цвет} или список цветов (None — без
    заливки); cols — {номер: цвет текста}; nums — подписывать номера клеток над полоской (start — номер первой);
    hi — номера клеток с золотой рамкой; dash — номера пунктирных клеток; dots — «…» справа.
    Верх полоски в y0 (номера стоят выше, на y0 − 2). Ширина: len(vals) · w."""
    s = ''
    for i, v in enumerate(vals):
        n = start + i
        f = (fills.get(n) if isinstance(fills, dict) else fills[i]) if fills else None
        c = (cols or {}).get(n, LAB)
        st, sw = (GOLD, 0.9) if n in hi else (DIM, 0.4)
        s += cell(x0 + i * w, y0, v, f, 0.45 if f else 0.3, st, sw, c, w=w, h=h, dash=n in dash)
        if nums:
            s += txt(x0 + i * w + w / 2, y0 - 2, n, GOLD if n in hi else MUT, 3, '700' if n in hi else '400')
    if dots:
        s += txt(x0 + len(vals) * w + 4, y0 + h / 2 + 1.4, '…', MUT, 4.6)
    return s


def table(nrows, ncols, val, fill=None, col=None, x0=0, y0=0, w=CW, h=CH, rowlab=True, collab=True, cstart=1,
          hi=None, dots=False):
    """Таблица: val(r, c) → содержимое клетки (None или '' — пустая), fill(r, c) → цвет заливки или None,
    col(r, c) → цвет текста или None, hi(r, c) → True для золотой рамки. Строки 1…nrows сверху вниз, столбцы
    cstart…cstart + ncols − 1 слева направо. Номера строк — слева (x0 − 3), номера столбцов — сверху (y0 − 2)."""
    s = ''
    for r in range(1, nrows + 1):
        if rowlab:
            s += txt(x0 - 3.2, y0 + (r - 1) * h + h / 2 + 1.1, r, MUT, 3, '400')
        for j in range(ncols):
            c = cstart + j
            x, y = x0 + j * w, y0 + (r - 1) * h
            hh = bool(hi and hi(r, c))
            s += cell(x, y, val(r, c), fill(r, c) if fill else None, 0.4, GOLD if hh else DIM, 0.9 if hh else 0.4,
                      (col(r, c) if col else None) or LAB, w=w, h=h)
    if collab:
        for j in range(ncols):
            s += txt(x0 + j * w + w / 2, y0 - 2, cstart + j, MUT, 3, '400')
    if dots:
        for r in range(1, nrows + 1):
            s += txt(x0 + ncols * w + 4, y0 + (r - 1) * h + h / 2 + 1.4, '…', MUT, 4.6)
    return s


def brace(x1, x2, y, label='', col=GOLD, up=True, size=3.4):
    """Скобка над (up) или под отрезком [x1, x2] на высоте y с подписью."""
    d = -2.2 if up else 2.2
    s = (f"<path d='M{x1:.2f} {y:.2f}V{y + d:.2f}H{x2:.2f}V{y:.2f}' fill='none' stroke='{col}' stroke-width='0.6'/>")
    if label:
        s += txt((x1 + x2) / 2, y + d + (-1.4 if up else size + 0.6), label, col, size, '700')
    return s


def arrow(x1, y1, x2, y2, col=GOLD, w=0.7, bend=0, uid='a'):
    """Стрелка из (x1, y1) в (x2, y2); bend — выгиб дуги (0 — прямая). uid — уникальный в пределах svg."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - bend
    m = (f"<defs><marker id='ah{uid}' viewBox='0 0 6 6' refX='5' refY='3' markerWidth='4' markerHeight='4' "
         f"orient='auto'><path d='M0 0L6 3L0 6z' fill='{col}'/></marker></defs>")
    return m + (f"<path d='M{x1:.2f} {y1:.2f}Q{mx:.2f} {my:.2f} {x2:.2f} {y2:.2f}' fill='none' stroke='{col}' "
                f"stroke-width='{w}' marker-end='url(#ah{uid})'/>")


def svg(inner, w, h, label='Рисунок', mw=560, x=-6, y=-7, pad=4):
    """Холст: содержимое занимает [0, w] × [0, h]; слева и сверху поле под номера (x, y), справа и снизу pad."""
    return (f"<svg viewBox='{x:.2f} {y:.2f} {w - x + pad:.2f} {h - y + pad:.2f}' role='img' aria-label='{label}' "
            f"style='max-width:{mw}px'>{inner}</svg>")


def fig(inner, cap=''):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f"<figure class='st'>{inner}{c}</figure>"


def save(V, name, src):
    """Пишет _md/<name>.vis.json; каждый ключ должен стоять ровно в одном обычном абзаце исходника src."""
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
    path = os.environ.get('T4P_SRC') or os.path.join(base, src)
    md = open(path).read()
    par = [re.sub(r'\s+', ' ', re.sub(r'[*`]', '', b)).strip() for b in re.split(r'\n\s*\n', md)
           if not b.lstrip().startswith(('#', '|', '>', '```', '<small>'))]
    for k in V:
        n = sum(k in b for b in par)
        assert n == 1, f'ключ «{k}» найден в {n} абзацах {os.path.basename(path)}'
    p = os.path.join(base, '_md', name + '.vis.json')
    json.dump(V, open(p, 'w'), ensure_ascii=False, indent=1)
    print(name, len(V), 'рисунков, ключи найдены в', os.path.basename(path))
