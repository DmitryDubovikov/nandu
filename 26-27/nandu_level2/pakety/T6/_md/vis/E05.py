"""Рисунки главы 5: дом из восьми этажей, схема ходов лифта в два ряда и цепочкой, обход по этажам."""
from ris import *

N = [str(i) for i in range(1, 9)]
EDGES = [(a, b) for a in N for b in N if int(b) - int(a) in (4, 5)]
CHAIN = list('48372615')


def house(cw=16, ch=9):
    """Дом: восемь клеток столбиком, этаж 1 внизу."""
    H = ch * 8
    s = f"<path d='M0 9 L{cw / 2 + 2} 1 L{cw + 4} 9 Z' fill='none' stroke='{INK}' stroke-width='0.5'/>"
    for i in range(8):
        y = 9 + H - ch * (i + 1)
        s += f"<rect x='2' y='{y}' width='{cw}' height='{ch}' fill='none' stroke='{INK}' stroke-width='0.5'/>"
        s += (f"<text x='{2 + cw / 2}' y='{y + ch * 0.68}' fill='{LAB}' font-size='5' text-anchor='middle' "
              f"font-weight='700'>{i + 1}</text>")
    return (f"<svg viewBox='-1 0 {cw + 6} {H + 10}' role='img' aria-label='Дом из восьми этажей, этаж 1 внизу' "
            f"style='max-width:110px'>{s}</svg>")


def trip(seq, dx=15, ch=9):
    """Обход: строка — этаж (1 внизу), столбец — очередь; отрезок — поездка лифта с числом этажей."""
    X = lambda i: 12 + dx * i
    Y = lambda f: 6 + ch * (8 - int(f))
    s = ''
    for f in N:
        s += f"<line x1='6' y1='{Y(f)}' x2='{X(7) + 6}' y2='{Y(f)}' stroke='{DIM}' stroke-width='0.3'/>"
        s += f"<text x='2.5' y='{Y(f) + 1.4}' fill='{MUT}' font-size='4' text-anchor='middle'>{f}</text>"
    for i, (u, v) in enumerate(zip(seq, seq[1:])):
        x1, y1, x2, y2 = X(i), Y(u), X(i + 1), Y(v)
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d * 3.6, (y2 - y1) / d * 3.6
        col = GOLD if int(v) > int(u) else BLUE
        s += (f"<line x1='{x1 + ux:.2f}' y1='{y1 + uy:.2f}' x2='{x2 - ux:.2f}' y2='{y2 - uy:.2f}' "
              f"stroke='{col}' stroke-width='1'/>")
    for i, f in enumerate(seq):
        s += f"<circle cx='{X(i)}' cy='{Y(f)}' r='3.6' fill='{BG}' stroke='{INK}' stroke-width='0.6'/>"
        s += (f"<text x='{X(i)}' y='{Y(f) + 1.5}' fill='{LAB}' font-size='4.2' text-anchor='middle' "
              f"font-weight='700'>{f}</text>")
    return (f"<svg viewBox='0 0 {X(7) + 7} {ch * 7 + 12}' role='img' aria-label='Обход {', '.join(seq)} по этажам' "
            f"style='max-width:480px'>{s}</svg>")


# В двух рядах ходы на четыре и на пять этажей различимы без пересечений.
R = Scheme({n: (24 * (i % 4), 25 if i < 4 else 0) for i, n in enumerate(N)}, EDGES)
STEP4 = [(a, b) for a, b in EDGES if int(b) - int(a) == 4]
C = Scheme({n: (17 * i, 0) for i, n in enumerate(CHAIN)}, EDGES)
assert {tuple(sorted(p)) for p in zip(CHAIN, CHAIN[1:])} == R.EK


def part(seq):
    """Цепочка: пройденная часть золотая, непройденные кружки тусклые."""
    return C.draw(gold=list(zip(seq, seq[1:])), marks=(seq[0],), focus=seq, dim_rest=True, mw=560,
                  aria='Путь ' + ', '.join(seq))


V = {}
V['Как Тобиас может обойти восемь этажей? Найди все возможности.'] = fig(house(), 'Дом: этажи 1, 2, …, 8.')
V['По таблице рисуем схему ходов: каждый этаж — кружок, каждый ход лифта — отрезок.'] = fig(
    R.draw(mw=405, gold=STEP4, aria='Ходы лифта на четыре и на пять этажей'),
    f"Вертикальные отрезки — поездки {b('на 4 этажа')}, наклонные — на 5. Ехать можно в обе стороны.")
V['На этом пути стоят все восемь этажей ⇒ схема ходов'] = fig(
    C.draw(marks=('4', '5'), mw=560, aria='Та же схема ходов цепочкой 4, 8, 3, 7, 2, 6, 1, 5'),
    f"Та же схема, этажи переставлены: цепочка с концами {b('4 и 5')}.")
V['С этажа 3 поедем на 7 ⇒ на этажи 8 и 4 уже не попасть'] = fig(
    part(list('372615')) + part(list('384')),
    f"Начало на {b('этаже 3')}: вверху едем на 7, внизу едем на 8; тусклые этажи остались непройденными.")
V['Обход Тобиаса: 4, 8, 3, 7, 2, 6, 1, 5'] = fig(
    trip(CHAIN), f"Обход Тобиаса по этажам: {b('вверх на 4')}, {b('вниз на 5', BLUE)}, и так по очереди.")
save(V, 'T6_glava_05')
