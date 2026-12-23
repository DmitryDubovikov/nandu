"""Рисунки учебника Т4: числовая схема — места (кружки или клетки) в точках, отрезки-связи, обводки линий.

Файл главы: vis/E00.py … E07.py, задачи vis/z30_1.py, z50_1.py, z70_1.py, условия vis/zO_1.py …
    from ris import *
    PT = {'a': (0, 0), 'b': (20, 0), 'x': (10, 16)}          # имя места → центр
    ED = [('a', 'x'), ('b', 'x')]                              # отрезки между местами
    V = {}
    V['ключ — дословная фраза обычного абзаца'] = fig(svg(schema(PT, ED, given={'a': 5})), 'Подпись.')
    save(V, 'T4_glava_01')        # пишет _md/T4_glava_01.vis.json
Запуск: python3 vis/E01.py (из любой папки).
Цвета: given — данное число (светлое, жирное); nums — число, поставленное решением (золото);
labels — буква пустого места (серый курсив). Рисунок условия: только given и, если буквы даны условием, labels.
"""
import json, math, os
GOLD, BLUE, GREEN, RED, VIOLET = '#f0a83c', '#5ba8f5', '#5fd38d', '#f2686c', '#b48cf2'
INK, DIM, LAB, MUT = '#cfdae6', '#4a5866', '#e8eef6', '#93a1b1'
BG = '#121821'


def txt(x, y, s, col=LAB, size=4.6, w='600', anchor='middle', style=''):
    st = f" font-style='{style}'" if style else ''
    return f"<text x='{x:.2f}' y='{y:.2f}' fill='{col}' font-size='{size}' text-anchor='{anchor}' font-weight='{w}'{st}>{s}</text>"


def edge(PT, p, q, R=7, col=INK, w=0.6, sq=()):
    (x1, y1), (x2, y2) = PT[p], PT[q]
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
    def cut(name):   # до границы кружка (R) или квадрата (сторона 2R)
        if name in sq:
            return R / max(abs(ux), abs(uy))
        return R
    a, b = cut(p), cut(q)
    return (f"<line x1='{x1 + ux * a:.2f}' y1='{y1 + uy * a:.2f}' x2='{x2 - ux * b:.2f}' y2='{y2 - uy * b:.2f}' "
            f"stroke='{col}' stroke-width='{w}'/>")


def loop(PT, names, col, R=7, pad=3.2, op=0.16):
    """Обводка линии: толстая полупрозрачная полоса через центры мест names (по порядку).
    Замкнутую фигуру задай, повторив первое имя в конце."""
    pts = ' '.join(f"{PT[n][0]:.2f},{PT[n][1]:.2f}" for n in names)
    return (f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-opacity='{op}' "
            f"stroke-width='{2 * (R + pad):.2f}' stroke-linecap='round' stroke-linejoin='round'/>")


def schema(PT, ED=(), given=None, nums=None, labels=None, hi=(), fill=None, hedges=(), loops=(), sq=(), R=7,
           under='', over='', fs=6.4):
    """PT — {место: (x, y)}; ED — отрезки; given — {место: данное число}; nums — {место: число решения};
    labels — {место: буква}; hi — места с золотой обводкой; fill — {место: цвет} заливка;
    hedges — выделенные отрезки [(p, q)] или [(p, q, цвет)]; loops — [(места по порядку, цвет)] обводки линий;
    sq — места-квадраты (остальные — кружки); under / over — сырой SVG под схемой и над ней."""
    given, nums, labels, fill = given or {}, nums or {}, labels or {}, fill or {}
    hcol = {}
    for h in hedges:
        hcol[(h[0], h[1])] = h[2] if len(h) > 2 else GOLD
    s = under
    for names, col in loops:
        s += loop(PT, names, col, R)
    for p, q in ED:
        c = hcol.get((p, q)) or hcol.get((q, p))
        s += edge(PT, p, q, R, c or INK, 1.1 if c else 0.6, sq)
    for v, (x, y) in PT.items():
        st, w = (GOLD, 1.2) if v in hi else (INK, 0.6)
        f = f"fill='{fill[v]}' fill-opacity='0.30'" if v in fill else f"fill='{BG}'"
        if v in sq:
            s += f"<rect x='{x - R:.2f}' y='{y - R:.2f}' width='{2 * R}' height='{2 * R}' rx='1' {f} stroke='{st}' stroke-width='{w}'/>"
        else:
            s += f"<circle cx='{x:.2f}' cy='{y:.2f}' r='{R}' {f} stroke='{st}' stroke-width='{w}'/>"
        val, col = (given[v], LAB) if v in given else (nums[v], GOLD) if v in nums else (None, None)
        if val is not None:
            size = fs if len(str(val)) <= 2 else fs * 0.78 if len(str(val)) == 3 else fs * 0.62
            s += txt(x, y + size * 0.36, val, col, size, '700')
            if v in labels:
                s += txt(x + R + 1.0, y - R + 2.2, labels[v], MUT, 4, '400', 'start', 'italic')
        elif v in labels:
            lab = str(labels[v])
            size = 5.8 if len(lab) <= 2 else 4.6 if len(lab) <= 4 else 3.6
            s += txt(x, y + size * 0.36, lab, MUT, size, '400', style='italic')
    return s + over


def bbox(PT, R=7, pad=5):
    xs = [p[0] for p in PT.values()]; ys = [p[1] for p in PT.values()]
    return (min(xs) - R - pad, min(ys) - R - pad, max(xs) - min(xs) + 2 * (R + pad), max(ys) - min(ys) + 2 * (R + pad))


def svg(inner, PT=None, label='Схема', mw=320, R=7, pad=5, vb=None):
    """vb — (x, y, w, h); без него рамка считается по PT."""
    x, y, w, h = vb or bbox(PT, R, pad)
    return f"<svg viewBox='{x:.2f} {y:.2f} {w:.2f} {h:.2f}' role='img' aria-label='{label}' style='max-width:{mw}px'>{inner}</svg>"


def row(parts, PT, caps=None, label='Схемы', mw=680, R=7, pad=5, gap=4, vb=None):
    """Несколько схем в ряд: parts — список inner-строк schema(...), caps — подписи под каждой."""
    x0, y0, w, h = vb or bbox(PT, R, pad)
    caps = caps or [''] * len(parts)
    inner = ''
    for i, (g, cap) in enumerate(zip(parts, caps)):
        inner += f"<g transform='translate({i * (w + gap):.2f},0)'>{g}"
        if cap:
            inner += txt(x0 + w / 2, y0 + h + 3.5, cap, MUT, 4.6, '400')
        inner += '</g>'
    W = len(parts) * w + (len(parts) - 1) * gap
    H = h + (7 if any(caps) else 0)
    return f"<svg viewBox='{x0:.2f} {y0:.2f} {W:.2f} {H:.2f}' role='img' aria-label='{label}' style='max-width:{mw}px'>{inner}</svg>"


def swap(PT, p, q, col=BLUE, bend=9, R=7):
    """Двусторонняя дуга-стрелка между местами p и q: обмен чисел."""
    (x1, y1), (x2, y2) = PT[p], PT[q]
    dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d
    nx, ny = -uy, ux
    a = (x1 + ux * R * 0.7 + nx * R * 0.75, y1 + uy * R * 0.7 + ny * R * 0.75)
    b = (x2 - ux * R * 0.7 + nx * R * 0.75, y2 - uy * R * 0.7 + ny * R * 0.75)
    mx, my = (a[0] + b[0]) / 2 + nx * bend, (a[1] + b[1]) / 2 + ny * bend
    s = f"<path d='M{a[0]:.2f},{a[1]:.2f} Q{mx:.2f},{my:.2f} {b[0]:.2f},{b[1]:.2f}' fill='none' stroke='{col}' stroke-width='0.9'/>"
    for (px, py) in (a, b):
        ex, ey = px - mx, py - my; e = math.hypot(ex, ey); ex, ey = ex / e, ey / e
        bx, by = px - ex * 3.0, py - ey * 3.0
        s += f"<polygon points='{px:.2f},{py:.2f} {bx - ey * 1.6:.2f},{by + ex * 1.6:.2f} {bx + ey * 1.6:.2f},{by - ex * 1.6:.2f}' fill='{col}'/>"
    return s


def ring(cx, cy, r, col=INK, w=0.7, op=1.0, fillop=0):
    f = f"fill='{col}' fill-opacity='{fillop}'" if fillop else "fill='none'"
    return f"<circle cx='{cx:.2f}' cy='{cy:.2f}' r='{r:.2f}' {f} stroke='{col}' stroke-opacity='{op}' stroke-width='{w}'/>"


def poly(pts, col=INK, w=0.7, fillop=0, close=True):
    d = ' '.join(f"{x:.2f},{y:.2f}" for x, y in pts)
    f = f"fill='{col}' fill-opacity='{fillop}'" if fillop else "fill='none'"
    tag = 'polygon' if close else 'polyline'
    return f"<{tag} points='{d}' {f} stroke='{col}' stroke-width='{w}' stroke-linejoin='round'/>"


def fig(inner, cap=''):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f"<figure class='st'>{inner}{c}</figure>"


def save(V, name):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', name + '.vis.json')
    json.dump(V, open(p, 'w'), ensure_ascii=False, indent=1)
    print(name, len(V), 'рисунков')
