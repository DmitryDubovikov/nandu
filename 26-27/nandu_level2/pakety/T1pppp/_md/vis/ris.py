"""Рисунки учебника Т1⁗: полоса групп с двумя скобками внахлёст, полоса из равных кирпичиков, схема из стрелок.

Стиль — idealnye_resheniya/_md/vis/T1pppp_reg_2013_1.py. Файл главы: E01.py … E06.py, задачи z30_1.py, z70_1.py, условия zO_1.py …
    from ris import *
    V = {}
    V['ключ — фраза абзаца решения'] = fig(gruppy([...], top=[...], bottom=[...]), 'Подпись.')
    save(V, 'T1pppp_glava_01')
"""
import json, os, zlib
GOLD, BLUE, GREEN, RED, VIOLET = '#f0a83c', '#5ba8f5', '#5fd38d', '#f2686c', '#b48cf2'
INK, DIM, LAB, MUT = '#cfdae6', '#4a5866', '#e8eef6', '#93a1b1'
BG = '#121821'

def txt(x, y, s, col=LAB, size=3.6, w='600', anchor='middle'):
    return f"<text x='{x:.2f}' y='{y:.2f}' fill='{col}' font-size='{size}' text-anchor='{anchor}' font-weight='{w}'>{s}</text>"
def num(x, y, s, size=4.2):
    return f"<text x='{x:.2f}' y='{y:.2f}' fill='{LAB}' font-size='{size}' text-anchor='middle' font-weight='700' stroke='{BG}' stroke-width='1.6' paint-order='stroke' stroke-linejoin='round'>{s}</text>"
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

def gruppy(zones, top=(), bottom=(), label='Группы', mw=560, grid=False):
    """Полоса целого, разделённая на группы, со скобками внахлёст (главный рисунок учебника Т1⁗).

    zones  = [(название группы, подпись внутри под названием или None, ширина в единицах, цвет)] слева направо:
             обычно «только A» BLUE, «оба» GOLD, «только B» GREEN, «ни одного» MUT. Цвет DIM — группа погашена.
             Название длинное для узкой группы — дай группе ширину побольше: полоса не в масштабе.
    top    = [(первая группа, последняя группа, подпись, цвет)] — скобки над полосой (все, у кого первый признак);
    bottom = то же под полосой; пятый элемент 1 — второй ярус ниже (скобка «всего»). Номера групп с 0.
    grid=True — единицы ширины нарисованы кирпичиками (когда группы — доли одного целого).
    """
    tot = sum(z[2] for z in zones)
    u = 104 / tot
    X0, H = 5, 14
    Y = 12 if top else 4
    s, x, xs = '', X0, []
    for name, val, w, col in zones:
        on = col != DIM
        if grid:
            for i in range(w):
                s += f"<rect x='{x + i * u:.2f}' y='{Y}' width='{u:.2f}' height='{H}' fill='{col}' fill-opacity='{0.22 if on else 0.10}' stroke='{INK if on else DIM}' stroke-width='0.35'/>"
            s += f"<rect x='{x:.2f}' y='{Y}' width='{w * u:.2f}' height='{H}' fill='none' stroke='{col}' stroke-width='0.9'/>"
        else:
            s += f"<rect x='{x:.2f}' y='{Y}' width='{w * u:.2f}' height='{H}' fill='{col}' fill-opacity='{0.22 if on else 0.10}' stroke='{col}' stroke-width='0.9'/>"
        c = col if on else MUT
        if val is None:
            s += _h(x + w * u / 2, Y + H / 2 + 1.2, name, c, 3.0)
        else:
            s += _h(x + w * u / 2, Y + 5.4, name, c, 3.0) + _h(x + w * u / 2, Y + 10.8, val, c, 3.6)
        xs.append((x, x + w * u)); x += w * u
    def brace(a, b, lab, col, up, lvl=0):
        x1, x2 = xs[a][0] + .6, xs[b][1] - .6
        y = Y - 2.5 if up else Y + H + 2.5 + 7.5 * lvl
        d = f'M{x1:.2f} {y + 1.8}V{y}H{x2:.2f}V{y + 1.8}' if up else f'M{x1:.2f} {y - 1.8}V{y}H{x2:.2f}V{y - 1.8}'
        return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='0.8'/>" + txt((x1 + x2) / 2, y - 1.6 if up else y + 4.4, lab, col, 3.6)
    for b in top: s += brace(b[0], b[1], b[2], b[3], True)
    lv = 0
    for b in bottom:
        l = b[4] if len(b) > 4 else 0; lv = max(lv, l)
        s += brace(b[0], b[1], b[2], b[3], False, l)
    h = Y + H + (2 if not bottom else 9.5 + 7.5 * lv)
    return svg(s, label, 114, h, mw)

def _h(x, y, s, col, size=3.4):
    return f"<text x='{x:.2f}' y='{y:.2f}' fill='{col}' font-size='{size}' text-anchor='middle' font-weight='700' stroke='{BG}' stroke-width='1.3' paint-order='stroke' stroke-linejoin='round'>{s}</text>"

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
