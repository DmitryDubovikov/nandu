# Рисунок условия T6-O-2: подвеска — большой кружок 1 сверху, большой кружок 2 снизу, маленькие 3, 4, 5, 6 в ряд между ними.
import math
from ris import *


class Podveska(Scheme):
    """Scheme с двумя размерами кружков: большие 1 и 2, маленькие 3, 4, 5, 6."""
    RAD = {'1': 8, '2': 8}

    def _rad(self, n):
        return self.RAD.get(n, 4.6)

    def _node(self, n, *a):
        old = self.r, self.font
        self.r = self._rad(n)
        self.font = 6.4 if self.r > 5 else 4.6
        s = super()._node(n, *a)
        self.r, self.font = old
        return s

    def _edge(self, u, v, col, w):
        (x1, y1), (x2, y2) = self.P[u], self.P[v]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        a, c = self._rad(u), self._rad(v)
        return (f"<line x1='{x1 + ux * a:.2f}' y1='{y1 + uy * a:.2f}' x2='{x2 - ux * c:.2f}' y2='{y2 - uy * c:.2f}' "
                f"stroke='{col}' stroke-width='{w}'/>")


S = Podveska({'1': (40, 12), '2': (40, 68), '3': (10, 40), '4': (30, 40), '5': (50, 40), '6': (70, 40)},
             ['13', '14', '15', '16', '23', '24', '25', '26'], pad=6)
V = {}
V['Сколькими различными способами Флоренсия может раскрасить бусины подвески?'] = fig(
    S.draw(mw=300, aria='Подвеска: большие кружки 1 и 2, маленькие кружки 3, 4, 5, 6 между ними'), 'Подвеска.')
save(V, 'T6-O-2')
