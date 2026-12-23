"""Рисунки учебника Т6: схема из кружков и отрезков (граф), раскраски, обходы, полоска клеток.

Стиль — idealnye_resheniya/_md/vis/T6_prov_2023_3.py и resheniya_korpusa/T6/_md/vis/T6_nac_2022_6.py.
Файл главы: E00.py … E07.py, задачи z30_1.py, z50_1.py, z70_1.py, условия zO_1.py …
    from ris import *
    S = Scheme({'1': (10, 10), '2': (40, 10), '3': (40, 40)}, ['12', '23'])    # кружки (x, y) и отрезки
    V = {}
    V['ключ — фраза абзаца с числами своей задачи'] = fig(S.draw(), 'Подпись.')
    V['другой ключ'] = fig(S.draw(paint={'1': 'к', '2': 'сз'}, focus='12', marks='3', gold=['12']), '…')
    save(V, 'T6_glava_01')
Рисунок условия — S.draw() без раскраски, подсветки и колец: подсказок в условии нет.
Имена кружков — строки ('1', '10', 'A'); отрезок — строка из двух односимвольных имён ('12') или пара ('1', '10').
"""
import json, math, os
RED, BLUE, GREEN, GOLD, VIOLET, WHITE = '#f2686c', '#5ba8f5', '#5fd38d', '#f0a83c', '#b48cf2', '#f4f6fa'
INK, DIM, LAB, MUT, BG = '#cfdae6', '#4a5866', '#e8eef6', '#93a1b1', '#0d1117'
# буквы цветов: к — красный, с — синий, з — зелёный, ж — жёлтый, ф — фиолетовый, б — белый
COL = {'к': RED, 'с': BLUE, 'з': GREEN, 'ж': GOLD, 'ф': VIOLET, 'б': WHITE}


def _pair(e):
    return (e[0], e[1]) if not isinstance(e, str) or len(e) == 2 else tuple(e.split('-'))


def _key(u, v):
    return tuple(sorted((u, v)))


class Scheme:
    """Схема: P — {имя кружка: (x, y)}, edges — отрезки, r — радиус кружка, touch=True — кружки касаются (отрезков нет)."""

    def __init__(self, P, edges, r=5, touch=False, pad=3, font=4.6):
        self.P, self.r, self.touch, self.font = dict(P), r, touch, font
        self.E = [_pair(e) for e in edges]
        self.EK = {_key(u, v) for u, v in self.E}
        for u, v in self.E:
            assert u in self.P and v in self.P, (u, v)
        xs = [p[0] for p in self.P.values()]; ys = [p[1] for p in self.P.values()]
        m = r + pad
        self.box = (min(xs) - m, min(ys) - m, max(xs) - min(xs) + 2 * m, max(ys) - min(ys) + 2 * m)

    def adj(self, n):
        return sorted([v if u == n else u for u, v in self.E if n in (u, v)])

    def _edge(self, u, v, col, w):
        (x1, y1), (x2, y2) = self.P[u], self.P[v]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        R = self.r
        return (f"<line x1='{x1 + ux * R:.2f}' y1='{y1 + uy * R:.2f}' x2='{x2 - ux * R:.2f}' y2='{y2 - uy * R:.2f}' "
                f"stroke='{col}' stroke-width='{w}'/>")

    def _node(self, n, paint, ring, mark, label):
        x, y = self.P[n]; R = self.r; s = ''
        if mark:
            s += f"<circle cx='{x:.2f}' cy='{y:.2f}' r='{R + 1.6}' fill='none' stroke='{GOLD}' stroke-width='0.9'/>"
        if paint and len(paint) >= 2:          # несколько возможных цветов — секторы
            k = len(paint)
            for i, ch in enumerate(paint):
                a0, a1 = 2 * math.pi * i / k - math.pi / 2, 2 * math.pi * (i + 1) / k - math.pi / 2
                s += (f"<path d='M{x:.2f} {y:.2f} L{x + R * math.cos(a0):.2f} {y + R * math.sin(a0):.2f} "
                      f"A {R} {R} 0 0 1 {x + R * math.cos(a1):.2f} {y + R * math.sin(a1):.2f} Z' fill='{COL[ch]}'/>")
            s += f"<circle cx='{x:.2f}' cy='{y:.2f}' r='{R}' fill='none' stroke='{ring}' stroke-width='0.6'/>"
            tc = BG
        elif paint:
            s += f"<circle cx='{x:.2f}' cy='{y:.2f}' r='{R}' fill='{COL[paint]}' stroke='{ring}' stroke-width='0.6'/>"
            tc = BG
        else:
            s += f"<circle cx='{x:.2f}' cy='{y:.2f}' r='{R}' fill='none' stroke='{ring}' stroke-width='0.7'/>"
            tc = ring if ring != INK else LAB
        if label:
            s += (f"<text x='{x:.2f}' y='{y + self.font * 0.37:.2f}' fill='{tc}' font-size='{self.font}' "
                  f"text-anchor='middle' font-weight='700'>{n}</text>")
        return s

    def draw(self, paint=None, focus=None, gold=(), red=(), marks=(), dim_rest=False, labels=True, mw=340, aria='Схема'):
        """paint — {кружок: 'к' или 'сз' (секторы возможных цветов)}; focus — яркие кружки и отрезки между ними,
        остальное тусклое (весь чертёж всегда на месте); gold, red — выделенные отрезки; marks — кружки в золотом кольце;
        dim_rest — все невыделенные отрезки тусклые (для обходов)."""
        paint = paint or {}
        foc = set(focus) if focus is not None else set(self.P)
        g = {_key(*_pair(e)) for e in gold}; rd = {_key(*_pair(e)) for e in red}
        assert g <= self.EK and rd <= self.EK, 'выделен отрезок, которого нет на схеме'
        s = ''
        if not self.touch:
            for u, v in self.E:
                k = _key(u, v)
                if k in g: s += self._edge(u, v, GOLD, 1.1)
                elif k in rd: s += self._edge(u, v, RED, 1.1)
                else: s += self._edge(u, v, INK if (u in foc and v in foc and not dim_rest) else DIM, 0.7)
        for n in self.P:
            s += self._node(n, paint.get(n), INK if n in foc else DIM, n in marks, labels)
        x, y, w, h = self.box
        st = f" style='max-width:{mw}px'" if mw else ''
        return f"<svg viewBox='{x:.1f} {y:.1f} {w:.1f} {h:.1f}' role='img' aria-label='{aria}'{st}>{s}</svg>"

    def route(self, seq, mw=260):
        """Обход: отрезки пути золотые, остальные тусклые, первый кружок в кольце. Проверяет, что каждый ход есть на схеме."""
        pairs = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]
        assert all(_key(*p) in self.EK for p in pairs), seq
        return self.draw(gold=pairs, marks=(seq[0],), dim_rest=True, mw=mw, aria='Обход ' + ', '.join(seq))


def ring(names, cx, cy, rad, start=-90):
    """Координаты кружков по кругу: names по часовой стрелке, первый — под углом start (−90 — сверху)."""
    n = len(names)
    return {nm: (cx + rad * math.cos(math.radians(start + 360 * i / n)), cy + rad * math.sin(math.radians(start + 360 * i / n)))
            for i, nm in enumerate(names)}


def strip(n, label='Полоска', cw=10, names=None, mw=None, paint=None):
    """Полоска 1 × n с номерами в клетках (рисунок условия для ходов по правилу)."""
    names = names or [str(i + 1) for i in range(n)]; paint = paint or {}
    s = ''
    for i, nm in enumerate(names):
        x = 1 + cw * i
        f = COL[paint[nm]] if nm in paint else 'none'
        s += f"<rect x='{x}' y='1' width='{cw}' height='{cw}' fill='{f}' stroke='{INK}' stroke-width='0.5'/>"
        s += (f"<text x='{x + cw / 2}' y='{1 + cw * 0.68}' fill='{BG if nm in paint else LAB}' font-size='{cw / 2}' "
              f"text-anchor='middle' font-weight='700'>{nm}</text>")
    return f"<svg viewBox='0 0 {cw * n + 2} {cw + 2}' role='img' aria-label='{label}' style='max-width:{mw or 62 * n}px'>{s}</svg>"


def fig(inner, cap=''):
    c = f"<figcaption>{cap}</figcaption>" if cap else ''
    return f"<figure class='st'>{inner}{c}</figure>"


def grid(cells, cap=''):
    """Несколько рисунков в ряд: cells = [(svg, подпись под ним), …]."""
    c = ''.join(f"<div class='cell'>{s}<p class='ccap'>{t}</p></div>" for s, t in cells)
    return fig(f"<div class='fgrid2'>{c}</div>", cap)


def b(text, col=GOLD):
    """Цветное слово в подписи: f"{b('кружки 1 и 3')} закрашены первыми"."""
    return f"<b style='color:{col}'>{text}</b>"


def save(V, name):
    """Пишет _md/<name>.vis.json рядом с папкой vis."""
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), name + '.vis.json')
    json.dump(V, open(out, 'w'), ensure_ascii=False, indent=1)
    print(len(V), 'figures →', os.path.basename(out))
