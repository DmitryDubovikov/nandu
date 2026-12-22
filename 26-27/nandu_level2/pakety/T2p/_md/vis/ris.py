"""Общие средства рисунков учебника Т2′: чертёж задаётся точками и отрезками, координаты — в кирпичах или см, y вверх.

    from ris import *
    f = Ris(PT, SEG, U=6)          # PT = {'A': (0, 0), …}, SEG = ['AB', 'BC', …]; U — единиц SVG на единицу длины
    f.uslovie()                    # рисунок условия: светлые отрезки, точки, буквы — без меток и сетки
    f.risunok(sloi, подпись)       # весь чертёж тусклым + слои поверх + буквы
Каждый рисунок решения — весь чертёж условия тусклым, подсветка сверху (CHECKLIST, «Геометрия», п. 7).
"""
import json, sys
GOLD, BLUE, GREEN, RED, VIO = '#f0a83c', '#5ba8f5', '#5fd38d', '#f2686c', '#c58af9'
INK, DIM, LAB, MUT, GRID = '#cfdae6', '#4a5866', '#e8eef6', '#93a1b1', '#3e4b58'
r2 = lambda v: round(v, 2)


class Ris:
    def __init__(self, PT, SEG, U=6, off=None, pole=9, mw=460):
        self.PT, self.SEG, self.U, self.mw, self.pole = PT, SEG, U, mw, pole
        xs, ys = [p[0] for p in PT.values()], [p[1] for p in PT.values()]
        self.x0, self.x1, self.y0, self.y1 = min(xs), max(xs), min(ys), max(ys)
        cx, cy = (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2
        self.off = {}
        for n, (x, y) in PT.items():      # буква — наружу от середины чертежа; поправки — параметром off
            dx = 0 if self.x0 < x < self.x1 else (3.2 if x > cx else -3.2)
            dy = 1.2 if self.y0 < y < self.y1 else (-2.2 if y > cy else 4.4)
            self.off[n] = (dx, dy)
        self.off.update(off or {})

    def xy(self, p):
        p = self.PT[p] if isinstance(p, str) else p
        return r2(self.U * (p[0] - self.x0)), r2(self.U * (self.y1 - p[1]))

    def line(self, a, b, col=GOLD, w=1.1, dash=False, cls=''):
        (x1, y1), (x2, y2) = self.xy(a), self.xy(b)
        d = " stroke-dasharray='1.6 1.2'" if dash else ''
        return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{col}' stroke-width='{w}' stroke-linecap='round'{d}{cls}/>"

    def poly(self, pts, col=GOLD, op=0.35, w=1.0):
        s = ' '.join('%s,%s' % self.xy(p) for p in pts)
        return f"<polygon points='{s}' fill='{col}' fill-opacity='{op}' stroke='{col}' stroke-width='{w}' stroke-linejoin='round'/>"

    def txt(self, p, s, dx=0, dy=0, col=GOLD, size=3.2):
        X, Y = self.xy(p)
        return f"<text x='{r2(X + dx)}' y='{r2(Y + dy)}' fill='{col}' font-size='{size}' text-anchor='middle' font-weight='600'>{s}</text>"

    def met(self, a, b, s, gde, col=GOLD, size=3.2, t=0.5):
        """Метка длины отрезка ab: gde — 'n' под, 'v' над, 'l' слева, 'p' справа; t — где на отрезке."""
        a, b = (self.PT[q] if isinstance(q, str) else q for q in (a, b))
        m = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        k = max(0, len(s) - 2) * 0.9
        dx, dy = {'n': (0, 4.4), 'v': (0, -1.8), 'l': (-3.6 - k, 1.1), 'p': (3.6 + k, 1.1)}[gde]
        return self.txt(m, s, dx, dy, col, size)

    def zas(self, p, vert=False, col=GOLD, h=1.5, w=0.9):
        """Засечка поперёк отрезка: vert=False — на горизонтальном отрезке, True — на вертикальном."""
        X, Y = self.xy(p)
        a = (X - h, Y, X + h, Y) if vert else (X, Y - h, X, Y + h)
        return "<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='%s' stroke-linecap='round'/>" % (*map(r2, a), col, w)

    def razmer(self, a, b, s, dy=8, col=GOLD):
        """Размерная линия горизонтального отрезка, вынесенная вниз (dy > 0) или вверх (dy < 0) на dy единиц SVG."""
        (x1, y), (x2, _) = self.xy(a), self.xy(b)
        Y = r2(y + dy)
        t = lambda x: f"<line x1='{x}' y1='{Y - 1}' x2='{x}' y2='{Y + 1}' stroke='{col}' stroke-width='0.5'/>"
        return (f"<line x1='{x1}' y1='{Y}' x2='{x2}' y2='{Y}' stroke='{col}' stroke-width='0.5'/>" + t(x1) + t(x2) +
                f"<text x='{r2((x1 + x2) / 2)}' y='{r2(Y + (4.2 if dy > 0 else -1.6))}' fill='{col}' font-size='3.2' text-anchor='middle' font-weight='600'>{s}</text>")

    def setka(self, x0, y0, x1, y1, col=GRID, w=0.3):
        n = lambda a, b: range(int(b - a) + 1)
        return (''.join(self.line((x0 + i, y0), (x0 + i, y1), col, w) for i in n(x0, x1)) +
                ''.join(self.line((x0, y0 + j), (x1, y0 + j), col, w) for j in n(y0, y1)))

    def pryamoy(self, v, a, b, col=INK, s=1.6):
        """Знак прямого угла при вершине v между лучами va и vb."""
        V, A, B = self.xy(v), self.xy(a), self.xy(b)
        def e(P):
            d = ((P[0] - V[0]) ** 2 + (P[1] - V[1]) ** 2) ** 0.5
            return (P[0] - V[0]) / d * s, (P[1] - V[1]) / d * s
        (ax, ay), (bx, by) = e(A), e(B)
        pts = [(V[0] + ax, V[1] + ay), (V[0] + ax + bx, V[1] + ay + by), (V[0] + bx, V[1] + by)]
        return "<polyline points='" + ' '.join(f'{r2(x)},{r2(y)}' for x, y in pts) + f"' fill='none' stroke='{col}' stroke-width='0.45'/>"

    def chertezh(self, col=DIM, w=0.45):
        return ''.join(self.line(s[0], s[1], col, w) for s in self.SEG)

    def bukvy(self, col=MUT):
        out = ''
        for n in self.PT:
            X, Y = self.xy(n)
            out += f"<circle cx='{X}' cy='{Y}' r='0.75' fill='{col}'/>" + self.txt(n, n, *self.off[n], col, 3.4)
        return out

    def svg(self, inner, label, niz=0, verh=0, mw=None):
        p = self.pole
        vb = (-p, -p - verh, r2(self.U * (self.x1 - self.x0) + 2 * p), r2(self.U * (self.y1 - self.y0) + 2 * p + niz + verh))
        return f"<svg viewBox='{' '.join(map(str, vb))}' role='img' aria-label='{label}' style='max-width:{mw or self.mw}px'>{inner}</svg>"

    def uslovie(self, zakraska='', podpis='', **kw):
        """Рисунок условия: статичный, в масштабе, без сетки, разрезов и длин."""
        return figure(self.svg(zakraska + self.chertezh(INK, 0.55) + self.bukvy(LAB), 'Рисунок условия', **kw), podpis)

    def risunok(self, sloi, podpis='', label='Рисунок решения', fon='', **kw):
        return figure(self.svg(fon + self.chertezh() + sloi + self.bukvy(), label, **kw), podpis)


def figure(inner, podpis=''):
    return f"<figure class='st'>{inner}" + (f'<figcaption>{podpis}</figcaption>' if podpis else '') + '</figure>'


def cv(col, s):
    return f"<b style='color:{col}'>{s}</b>"


def zapisat(V, put):
    json.dump(V, open(put, 'w'), ensure_ascii=False, indent=1)
    print(len(V), 'рисунков →', put)
