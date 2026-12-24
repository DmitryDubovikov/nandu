"""Рисунки задачи T4p-30-1: ночи смотрителя маяка, куски 1, 2, 3, … ночей, дежурство и отдых по очереди."""
from ris import *

FON = {'Д': '#f2cf63', 'О': '#33527d'}
INKC = {'Д': '#1b2430', 'О': '#ffffff'}
W = 12
LEG = 'Д — дежурит, О — отдыхает.'

NOCHI, KUSKI = [None], []                 # NOCHI[n] — занятие в ночь n; KUSKI — (номер, первая ночь, последняя ночь)
for d in range(1, 13):
    KUSKI.append((d, len(NOCHI), len(NOCHI) + d - 1))
    NOCHI += ['Д' if d % 2 else 'О'] * d


def ryad(n1, n2, vsego=70):
    """Ночи n1…n2 подряд с номерами; ночи после vsego — пустые пунктирные клетки."""
    s = ''
    for n in range(n1, n2 + 1):
        x, z = (n - n1) * W, NOCHI[n]
        if n <= vsego:
            s += cell(x, 0, z, FON[z], 1, BG, 0.8, INKC[z], w=W)
        else:
            s += rect(x + 0.4, 0.4, W - 0.8, CH - 0.8, dash=True, stroke=MUT)
        s += txt(x + W / 2, -2, n, MUT, 4.3, '500')
    return s


def skobki(n1, n2):
    s = ''
    for d, a, b in KUSKI:
        a, b = max(a, n1), min(b, n2)
        if a <= b:
            s += brace((a - n1) * W + 0.8, (b - n1 + 1) * W - 0.8, CH + 1.5, f'кусок {d}', up=False, size=3)
    return s


def tochki(x):
    return txt(x, CH / 2 + 1.4, '…', MUT, 5)


V = {}
V['Сколько всего ночей из этих 70 он дежурил?'] = fig(
    svg(ryad(1, 15) + tochki(15 * W + 5), 15 * W + 8, CH, 'Первые пятнадцать ночей', mw=700),
    'Первые пятнадцать ночей. ' + LEG)
V['кусок 1 — это ночь 1, кусок 2 — это ночи 2 и 3'] = fig(
    svg(ryad(1, 15) + skobki(1, 15) + tochki(15 * W + 5), 15 * W + 8, CH + 8, 'Куски первых пятнадцати ночей', mw=700),
    'Первые пять кусков.')
V['ночь 70 лежит в куске 12.'] = fig(
    svg(tochki(-5) + ryad(64, 78) + skobki(64, 78), 15 * W, CH + 8, 'Конец куска 11 и кусок 12', mw=700, x=-9),
    'Конец куска 11 и кусок 12. Пунктиром ночи, которые ещё не прошли.')

save(V, 'T4p-30-1', '_md/T4p-30.md')
