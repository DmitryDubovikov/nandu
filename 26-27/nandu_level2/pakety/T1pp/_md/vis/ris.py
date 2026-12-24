"""Рисунки учебника Т1″: таблица моментов, таблица шагов (дней), полоса из равных кирпичиков, таблица, схема из стрелок.

Стиль — idealnye_resheniya/_md/vis/T1p_nac_2024_4.py. Файл главы: E00.py … E09.py, задачи z30_1.py, z50_1.py, z70_1.py, условия zO_1.py …
    from ris import *
    V = {}
    V['ключ — фраза абзаца решения'] = fig(bars([...]), 'Подпись.')
    save(V, 'T1pp_glava_01')
"""
import json, os, zlib
GOLD, BLUE, GREEN, RED, VIOLET = '#f0a83c', '#5ba8f5', '#5fd38d', '#f2686c', '#b48cf2'
INK, DIM, LAB, MUT = '#cfdae6', '#4a5866', '#e8eef6', '#93a1b1'
BG = '#121821'

def txt(x, y, s, col=LAB, size=3.6, w='600', anchor='middle'):
    return f"<text x='{x:.2f}' y='{y:.2f}' fill='{col}' font-size='{size}' text-anchor='{anchor}' font-weight='{w}'>{s}</text>"
def num(x, y, s, size=4.2):
    return f"<text x='{x:.2f}' y='{y:.2f}' fill='{LAB}' font-size='{size}' text-anchor='middle' font-weight='700' stroke='{BG}' stroke-width='1.6' paint-order='stroke'>{s}</text>"
def svg(inner, label, w, h, mw=None):
    st = f" style='max-width:{mw}px'" if mw else ''
    return f"<svg viewBox='0 0 {w:g} {h:g}' role='img' aria-label='{label}'{st}>{inner}</svg>"
def fig(inner, cap=''):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f"<figure class='st'>{inner}{c}</figure>"

def bars(rows, label='Полоса', bw=None, mw=None, left=None):
    """Полосы одна под другой в одном масштабе (кирпичик у всех одной ширины, если не задан row['bw']).

    row = dict(parts=[(слово, кирпичиков, доля снизу, число внутри или None, цвет)],
               name='подпись слева', total='подпись скобки под всей полосой', bw=ширина кирпичика этой полосы)
    Число внутри есть — часть закрашена ярче. Соседние узкие части: слова пиши короткие, иначе налезут.
    """
    left = left if left is not None else (max([len(r.get('name', '')) for r in rows]) * 2.0 + 4 if any(r.get('name') for r in rows) else 5)
    nmax = max(sum(p[1] for p in r['parts']) for r in rows)
    bw = bw or 90 / nmax
    s, y, right = '', 8, 0
    for r in rows:
        b, x = r.get('bw') or bw, left
        x0 = x
        if r.get('name'): s += txt(left - 3, y + 6.3, r['name'], INK, 3.6, anchor='end')
        for word, k, frac, val, col in r['parts']:
            w = k * b
            for i in range(k):
                s += f"<rect x='{x + i * b:.2f}' y='{y}' width='{b:.2f}' height='10' fill='{col}' fill-opacity='{0.28 if val else 0.10}' stroke='{INK if val else DIM}' stroke-width='0.4'/>"
            s += f"<rect x='{x:.2f}' y='{y}' width='{w:.2f}' height='10' fill='none' stroke='{col}' stroke-width='0.9'/>"
            if word: s += txt(x + w / 2, y - 2.5, word, col)
            if frac: s += txt(x + w / 2, y + 14.6, frac, col)
            if val and k % 2 == 0: s += f"<rect x='{x + w / 2 - len(str(val)) * 1.3 - .6:.2f}' y='{y + 2}' width='{len(str(val)) * 2.6 + 1.2:.2f}' height='6' rx='1' fill='{BG}'/>"
            if val: s += num(x + w / 2, y + 6.4, val)
            x += w
        right = max(right, x)
        low = 15.5 if any(p[2] for p in r['parts']) else 11
        if r.get('total'):
            yy = y + low + 2.4
            s += f"<path d='M{x0 + .4:.2f} {yy - 1.6}V{yy}H{x - .4:.2f}V{yy - 1.6}' fill='none' stroke='{INK}' stroke-width='0.6'/>" + txt((x0 + x) / 2, yy + 4.4, r['total'], INK)
            low += 7.5
        y += low + 10
    return svg(s, label, right + 5, y - 8, mw)

def table(cols, rows, cells=None, hot=None, row_note=None, col_note=None, label='Таблица', cw=28, left=None, mw=None):
    """Таблица. cells = {(r, c): (текст, цвет)}; hot = (r, c) — общая клетка: её строка обведена зелёным, столбец синим;
    row_note / col_note — подпись доли у обведённой строки (справа) и столбца (снизу)."""
    left = left if left is not None else max(len(r) for r in rows) * 2.0 + 6
    y0, ch, R, C = 8, 12, len(rows), len(cols)
    s = ''.join(txt(left + (c + .5) * cw, 5.5, n, MUT, 3.4) for c, n in enumerate(cols))
    s += ''.join(txt(left - 3, y0 + (r + .5) * ch + 1.2, n, MUT, 3.4, anchor='end') for r, n in enumerate(rows))
    for r in range(R):
        for c in range(C):
            t = (cells or {}).get((r, c))
            f = f"fill='{t[1]}' fill-opacity='0.25'" if t and t[0] != '?' else "fill='none'"
            s += f"<rect x='{left + c * cw}' y='{y0 + r * ch}' width='{cw}' height='{ch}' {f} stroke='{DIM}' stroke-width='0.5'/>"
            if t: s += txt(left + (c + .5) * cw, y0 + (r + .5) * ch + 1.6, t[0], t[1], 4.6, '700')
    if hot:
        r, c = hot
        s += f"<rect x='{left + c * cw - .8}' y='{y0 - .8}' width='{cw + 1.6}' height='{R * ch + 1.6}' fill='none' stroke='{BLUE}' stroke-width='1.1' rx='1'/>"
        s += f"<rect x='{left - .4}' y='{y0 + r * ch - .4}' width='{C * cw + .8}' height='{ch + .8}' fill='none' stroke='{GREEN}' stroke-width='1.1' rx='1'/>"
        if col_note: s += txt(left + (c + .5) * cw, y0 + R * ch + 6, col_note, BLUE, 3.4)
        if row_note: s += txt(left + C * cw + 3, y0 + (r + .5) * ch + 1.2, row_note, GREEN, 3.4, anchor='start')
    w = left + C * cw + (len(row_note) * 2.0 + 6 if hot and row_note else 4)
    return svg(s, label, w, y0 + R * ch + (9 if hot and col_note else 3), mw)

def moments(cols, rows, moves=(), step=None, eq=False, eqs=None, label='Таблица моментов', cw=40, left=54, mw=760):
    """Таблица моментов (вид — idealnye_resheniya/_md/vis/T1pp_nac_2025_4.py).

    cols  = [(имя столбца, цвет)] — у кого или где лежат предметы.
    rows  = [(имя момента, подпись под именем или '', [клетка, …])] — строка на момент, клетки по числу столбцов.
    moves = [(откуда, куда, подпись стрелки, действие словами)] — действие между строкой r и r + 1 (по порядку);
            откуда / куда — номера столбцов с 0; откуда = None — стрелки нет, подпись (например '− 30') встаёт под столбцом «куда»;
            элемент может быть списком таких четвёрок, если в одном действии несколько переносов (подпись действия — у первой).
    step  = None — пустая таблица-план (все строки пунктиром); step = k — строки 1…k заполнены, новые клетки строки k золотом.
    eq    = True — в строке step вместо золотых клеток обведены клетки уравнения этого момента:
    eqs   = {номер момента с 1: (клетки, дуга, подпись справа)}: клетки — 'all' или список номеров столбцов;
            дуга — None или (i, j, подпись, стрелка ли): дуга под строкой от столбца i к столбцу j ('=' без стрелки, '+ 60' со стрелкой).
    Справа у каждой строки номер уравнения (k), если момент есть в eqs.
    """
    _ns[0] += 1; mid = f'mm{_ns[0]}_{zlib.crc32((label + str(rows) + str(step) + str(eq)).encode()) % 99991}'
    CH, GAP, ROW0, HEAD = 12, 30, 10, 7
    n = len(cols); eqs = eqs or {}
    cx = lambda i: left + i * (cw + 2)
    EQX = cx(n) + 26
    rowy = lambda r: ROW0 + r * (CH + GAP)
    s = (f"<defs><marker id='{mid}' viewBox='0 0 6 6' refX='5' refY='3' markerWidth='4' markerHeight='4' orient='auto'>"
         f"<path d='M0 0L6 3L0 6z' fill='context-stroke'/></marker></defs>")
    for i, (name, c) in enumerate(cols):
        s += txt(cx(i) + cw / 2, HEAD, name, c, 4.0)
    for r, (mname, msub, cells) in enumerate(rows):
        y = rowy(r)
        filled = step is not None and r < step
        cur = step is not None and r == step - 1
        lc = GOLD if cur else (INK if filled or step is None else DIM)
        if msub:
            s += txt(left - 3, y + CH / 2 - 1.0, mname, lc, 3.8, '700', anchor='end')
            s += txt(left - 3, y + CH / 2 + 3.6, msub, lc, 3.5, anchor='end')
        else:
            s += txt(left - 3, y + CH / 2 + 1.3, mname, lc, 3.8, '700', anchor='end')
        if (r + 1) in eqs:
            s += txt(EQX, y + CH / 2 + 1.3, f'({list(sorted(eqs)).index(r + 1) + 1})' if not isinstance(eqs[r + 1], dict) else eqs[r + 1]['n'], lc, 3.8)
        for i, (_, c) in enumerate(cols):
            if filled:
                s += f"<rect x='{cx(i)}' y='{y}' width='{cw}' height='{CH}' rx='1' fill='{c}' fill-opacity='0.12' stroke='{c}' stroke-width='0.5'/>"
                newc = cur and not eq and (r == 0 or cells[i] != rows[r - 1][2][i])
                s += txt(cx(i) + cw / 2, y + CH / 2 + 1.3, cells[i], GOLD if newc else LAB, 4.2, '700')
            else:
                s += f"<rect x='{cx(i)}' y='{y}' width='{cw}' height='{CH}' rx='1' fill='none' stroke='{DIM}' stroke-width='0.4' stroke-dasharray='1.2 1'/>"
        if cur and eq and (r + 1) in eqs:
            boxes, arc, right = eqs[r + 1]
            if boxes == 'all':
                s += f"<rect x='{cx(0) - 1.2}' y='{y - 1.2}' width='{cx(n - 1) + cw - cx(0) + 2.4}' height='{CH + 2.4}' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
            else:
                for k in boxes:
                    s += f"<rect x='{cx(k) - 1.2}' y='{y - 1.2}' width='{cw + 2.4}' height='{CH + 2.4}' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
            if right:
                s += txt(cx(n - 1) + cw + 3, y + CH / 2 + 5.6, right, GOLD, 3.4, '700', anchor='start')
            if arc:
                i, j, lbl, head = arc
                x1, x2, yb, d = cx(i) + cw / 2, cx(j) + cw / 2, y + CH + 1.4, 7
                mk = f" marker-end='url(#{mid})'" if head else ''
                s += f"<path d='M{x1} {yb} C{x1} {yb + d} {x2} {yb + d} {x2} {yb + 0.6}' fill='none' stroke='{GOLD}' stroke-width='0.8'{mk}/>"
                s += txt((x1 + x2) / 2, yb + 0.75 * d + 4.0, lbl, GOLD, 4.0, '700')
    for r, mv in enumerate(moves):
        y = rowy(r) + CH
        hot = step is not None and step == r + 2 and not eq
        c = GOLD if hot else (INK if step is not None and step >= r + 2 else DIM if step is not None else INK)
        parts = mv if isinstance(mv, list) else [mv]
        for q, (a, b, lbl, act) in enumerate(parts):
            dy = q * 7 - (len(parts) - 1) * 3.5
            if a is None:
                s += txt(cx(b) + cw / 2, y + GAP / 2 + 1.3 + dy, lbl, c, 3.8)
            else:
                x1, x2 = (cx(a) + cw / 2 + 2, cx(b) + cw / 2 - 2) if b > a else (cx(a) + cw / 2 - 2, cx(b) + cw / 2 + 2)
                s += f"<path d='M{x1} {y + GAP / 2 + 2.6 + dy}H{x2}' fill='none' stroke='{c}' stroke-width='{1.0 if hot else 0.6}' marker-end='url(#{mid})'/>"
                s += txt((x1 + x2) / 2, y + GAP / 2 - 0.6 + dy, lbl, c, 3.8)
        s += txt(left - 3, y + GAP / 2 - 0.4, f'действие {r + 1} → {r + 2}', c, 3.8, '700', anchor='end')
        s += txt(left - 3, y + GAP / 2 + 3.8, parts[0][3], c, 3.5, anchor='end')
    last = len(rows)
    h = rowy(last - 1) + CH + (12 if (step == last and eq and last in eqs and eqs[last][1]) else 2)
    # У многострочной подписи нижнего момента вторая строка ниже рамки клеток.
    if '<tspan' in rows[-1][1]:
        h = max(h, rowy(last - 1) + CH + 6)
    return svg(s, label, EQX + 12, h, mw)


def steps(cols, rows, deltas=True, gold=(), notes=None, arc=None, label='Таблица шагов', cw=26, left=26, mw=520):
    """Таблица шагов с числами (вид — resheniya_korpusa/T1pp/_md/vis/T1pp_nac_2017_1.py).

    cols = [(имя столбца, цвет)]; rows = [(подпись строки, [число, …])] по порядку; между соседними строками
    мелко подписано изменение каждого столбца (deltas=True); строка ('…', None) — пропуск.
    gold = номера строк (с 0), обведённых золотом; arc = подпись дуги справа между обведёнными строками ('+1 каждому');
    notes = {номер строки: (текст справа, цвет)}.
    """
    _ns[0] += 1; mid = f'st{_ns[0]}_{zlib.crc32((label + str(rows)).encode()) % 99991}'
    CH, GAP, y0 = 10, 6, 9
    n = len(cols)
    cx = lambda i: left + i * (cw + 2)
    s = (f"<defs><marker id='{mid}' viewBox='0 0 6 6' refX='5' refY='3' markerWidth='4' markerHeight='4' orient='auto'>"
         f"<path d='M0 0L6 3L0 6z' fill='{GOLD}'/></marker></defs>")
    for i, (nm, c) in enumerate(cols):
        s += txt(cx(i) + cw / 2, 6, nm, c, 4.0)
    ys = {}
    for k, (lab, vals) in enumerate(rows):
        y = y0 + k * (CH + GAP); ys[k] = y
        if vals is None:
            s += txt(cx(n // 2) + (cw / 2 if n % 2 else -1), y + CH / 2 + 1.4, '…', MUT, 4.6); continue
        hot = k in gold
        s += txt(left - 3, y + CH / 2 + 1.3, lab, GOLD if hot else INK, 3.6, '700', anchor='end')
        for i, (_, c) in enumerate(cols):
            s += f"<rect x='{cx(i)}' y='{y}' width='{cw}' height='{CH}' rx='1' fill='{c}' fill-opacity='0.12' stroke='{c}' stroke-width='0.5'/>"
            s += txt(cx(i) + cw / 2, y + CH / 2 + 1.4, vals[i], LAB, 4.2, '700')
        if hot:
            s += f"<rect x='{cx(0) - 1.2}' y='{y - 1.2}' width='{cx(n - 1) + cw - cx(0) + 2.4}' height='{CH + 2.4}' rx='2' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
        if deltas and k and rows[k - 1][1] is not None:
            for i in range(n):
                try: ch = vals[i] - rows[k - 1][1][i]
                except TypeError: continue
                t = f'+{ch}' if ch > 0 else f'−{-ch}' if ch < 0 else '0'
                dy = (0.65 if k - 1 in gold else 0) - (0.75 if hot else 0)  # золотая рамка занимает часть зазора: подпись — в середину свободной части
                s += txt(cx(i) + cw / 2, y - GAP / 2 + 1.2 + dy, t, MUT, 3.2)
    xr = cx(n - 1) + cw + 3
    g = sorted(gold)
    if arc:
        for d1, d2 in zip(g, g[1:]):
            y1, y2 = ys[d1] + CH / 2, ys[d2] + CH / 2
            s += f"<path d='M{xr} {y1} C{xr + 7} {y1} {xr + 7} {y2} {xr + 1} {y2}' fill='none' stroke='{GOLD}' stroke-width='0.8' marker-end='url(#{mid})'/>"
            s += txt(xr + 8, (y1 + y2) / 2 + 1.2, arc, GOLD, 3.4, '700', anchor='start')
    for k, (t, c) in (notes or {}).items():
        s += txt(xr, ys[k] + CH / 2 + 1.3, t, c, 3.4, '700', anchor='start')
    extra = max([len(arc or '') * 2 + 12] + [len(t) * 2 + 4 for t, _ in (notes or {}).values()] + [4])
    return svg(s, label, cx(n - 1) + cw + extra, y0 + len(rows) * (CH + GAP) - GAP + 2, mw)


_ns = [0]
def scheme(nodes, arrows, step=None, label='Схема решения'):
    """Схема-план. nodes = {ключ: (x, y, подпись)} (высота узла 10, ширина по подписи);
    arrows = [(откуда, куда, подпись данного)] в порядке разделов, стрелка по горизонтали, вертикали или уголком;
    узел без входящих стрелок — известное число (золотой); step = номер раздела (с 1): его стрелка золотая, следующие тусклые.
    У стрелок одного раздела можно задать номер четвёртым элементом: (откуда, куда, подпись, раздел)."""
    _ns[0] += 1; m = f'ah{_ns[0]}_{zlib.crc32((label + str(nodes)).encode()) % 99991}'
    W = {k: max(12, len(v[2]) * 2.15 + 5) for k, v in nodes.items()}
    s = f"<defs><marker id='{m}' viewBox='0 0 6 6' refX='5' refY='3' markerWidth='4' markerHeight='4' orient='auto'><path d='M0 0L6 3L0 6z' fill='context-stroke'/></marker></defs>"
    arrows = [(a + (i + 1,) if len(a) == 3 else a) for i, a in enumerate(arrows)]
    src = set(nodes) - {a[1] for a in arrows}
    for a, b, lab, k in arrows:
        (xa, ya, _), (xb, yb, _) = nodes[a], nodes[b]
        col = GOLD if step == k else INK if step is None or k < step else DIM
        if ya == yb: d, p = f'M{xa + W[a]:.1f} {ya + 5}H{xb - 1:.1f}', ((xa + W[a] + xb) / 2, ya + 2.8)
        elif xb > xa + W[a]: d, p = f'M{xa + W[a] / 2:.1f} {ya + (10 if yb > ya else 0)}V{yb + 5}H{xb - 1:.1f}', ((xa + W[a] / 2 + xb) / 2, yb + 2.8)
        else: d, p = f'M{xa + W[a] / 2:.1f} {ya + (10 if yb > ya else 0)}V{yb - 1 if yb > ya else yb + 11}', (xa + W[a] / 2 + 2 + len(lab) * 1.05, (ya + yb) / 2 + 6)
        s += f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{1.0 if step == k else 0.6}' marker-end='url(#{m})'/>"
        if lab: s += txt(p[0], p[1], lab, col, 3.4)
    for n, (x, y, name) in nodes.items():
        ks = [a[3] for a in arrows if a[1] == n]
        cur = step in ks if step else False
        col = GOLD if cur or n in src else INK if step is None or min(ks) < step else DIM
        s += f"<rect x='{x}' y='{y}' width='{W[n]:.1f}' height='10' rx='2' fill='{GOLD if cur else BG}' fill-opacity='{0.22 if cur else 1}' stroke='{col}' stroke-width='{1.0 if cur else 0.6}'/>" + txt(x + W[n] / 2, y + 6.3, name, col)
    return svg(s, label, max(x + W[k] for k, (x, y, _) in nodes.items()) + 3, max(v[1] for v in nodes.values()) + 14)

def save(V, name):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', name + '.vis.json')
    json.dump(V, open(p, 'w'), ensure_ascii=False, indent=1)
    print(name, len(V), 'рисунков')
