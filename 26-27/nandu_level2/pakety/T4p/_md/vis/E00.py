"""Глава 0 (ритуал): рисунки условий примеров 1, 2, 3, 5 и подсветка периода в решениях примеров 1 и 3."""
from ris import *

COL = {'К': RED, 'Ж': GOLD, 'С': BLUE, 'З': GREEN, 'Б': LAB}
V = {}


# пример 1: гирлянда, период 5
def lampa(n):
    return 'КЖСЖЗ'[(n - 1) % 5]


def girlyanda(nums):
    s = f"<path d='M0 0H{12 * CW + 2}' stroke='{MUT}' stroke-width='0.5'/>"
    for n in range(1, 13):
        x, t = (n - 0.5) * CW, lampa(n)
        s += f"<path d='M{x} 0V3' stroke='{MUT}' stroke-width='0.5'/>"
        s += f"<circle cx='{x}' cy='6.6' r='3.7' fill='{COL[t]}'/>" + txt(x, 8.1, t, BG, 4.2, '700')
        if nums:
            s += txt(x, 14.4, n, MUT, 3, '400')
    return s + txt(12 * CW + 5, 7.6, '…', MUT, 4.6)


V['Какого цвета лампочка 89'] = fig(svg(girlyanda(False), 12 * CW + 6, 11, 'Первые двенадцать лампочек гирлянды', y=-3),
                                    'К — красная, Ж — жёлтая, С — синяя, З — зелёная.')
br = ''.join(brace(a * CW + 0.8, b * CW - 0.8, 17, t, up=False) for a, b, t in
             ((0, 5, '5 лампочек'), (5, 10, '5 лампочек')))
V['Цвета повторяются через 5 лампочек'] = fig(svg(girlyanda(True) + br, 12 * CW + 6, 23, 'Период гирлянды', y=-3),
                                              'Лампочки 6–10 повторяют лампочки 1–5.')


# пример 2: забор, цвет через 3, высота через 2
def doska(n):
    return 'ЗЖС'[(n - 1) % 3], n % 2 == 1


s = ''
for n in range(1, 7):
    t, high = doska(n)
    x, h = (n - 1) * 11, 30 if high else 20
    top = 32 - h
    s += (f"<path d='M{x} 32V{top + 3}L{x + 4.5} {top}L{x + 9} {top + 3}V32Z' fill='{COL[t]}' fill-opacity='0.75' "
          f"stroke='{COL[t]}' stroke-width='0.5'/>")
    s += txt(x + 4.5, 37, n, MUT, 3.4, '400')
s += txt(6 * 11 + 3, 25, '…', MUT, 4.6)
V['Дедушка ставит забор из досок'] = fig(svg(s, 6 * 11 + 6, 38, 'Первые шесть досок забора', mw=380, y=-2))


# пример 3: марки змейкой в 3 строки
def shkaf(r, c):
    return 3 * (c - 1) + (r if c % 2 else 4 - r)


V['В какой строке и в каком столбце наклеена марка 94'] = fig(
    svg(table(3, 4, shkaf, dots=True), 4 * CW + 7, 3 * CH, 'Первые четыре столбца альбома', mw=300))
par = lambda r, c: BLUE if c <= 2 else GREEN
s = table(3, 4, shkaf, fill=par, hi=lambda r, c: r == 3 and c in (2, 4), dots=True)
s += brace(0.6, 2 * CW - 0.6, 3 * CH + 1.5, 'период', BLUE, up=False) \
    + brace(2 * CW + 0.6, 4 * CW - 0.6, 3 * CH + 1.5, 'рост +6', GREEN, up=False)
V['За период номера вырастают на 6'] = fig(svg(s, 4 * CW + 7, 3 * CH + 8, 'Рост за период', mw=320),
                                       'Марки 4 и 10 в одной строке, между их номерами разница 6.')


# пример 5: бусы, куски 1, 2, 3, 4
busy = ''.join(('К' if k % 2 else 'Б') * k for k in range(1, 5))
s = f"<path d='M-2 4H{len(busy) * 9 + 1}' stroke='{MUT}' stroke-width='0.6'/>"
for i, t in enumerate(busy):
    s += f"<circle cx='{i * 9 + 4.5}' cy='4' r='3.8' fill='{COL[t]}'/>"
    s += txt(i * 9 + 4.5, 12, i + 1, MUT, 3, '400')
s += txt(len(busy) * 9 + 4, 5.2, '…', MUT, 4.6)
V['Какого цвета бусина 40'] = fig(svg(s, len(busy) * 9 + 5, 13, 'Первые десять бусин', mw=460, y=-3))

save(V, 'T4p_glava_00', 'T4p_stranica.md')
