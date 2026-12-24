"""Рисунки главы 2 учебника Т4′: вышивка, форма с периодом 4 и цвет с периодом 6."""
from ris import *
FORMY = ['ромб', 'крест', 'круг', 'крест']
CVETA = ['красный', 'красный', 'синий', 'красный', 'синий', 'синий']
COL = {'красный': RED, 'синий': BLUE}
W = 11          # шаг между фигурами


def forma(n): return FORMY[(n - 1) % 4]
def cvet(n): return CVETA[(n - 1) % 6]


def figura(f, col, x, y, r=3.4, dash=False):
    """Фигура f цвета col с центром (x, y); dash — продолжение ряда за рисунком условия."""
    st = f"fill='{col}' fill-opacity='{0.2 if dash else 0.85}' stroke='{col}' stroke-width='{0.5 if dash else 0.4}' stroke-linejoin='round'"
    if dash:
        st += " stroke-dasharray='1.1 0.8'"
    if f == 'круг':
        return f"<circle cx='{x:.2f}' cy='{y:.2f}' r='{r * 0.9:.2f}' {st}/>"
    if f == 'ромб':
        return f"<path d='M{x:.2f} {y - r * 1.15:.2f}l{r:.2f} {r * 1.15:.2f}l{-r:.2f} {r * 1.15:.2f}l{-r:.2f} {-r * 1.15:.2f}z' {st}/>"
    t, q = r * 0.36, r          # крест: половина толщины и половина размаха
    p = [(-t, -q), (t, -q), (t, -t), (q, -t), (q, t), (t, t), (t, q), (-t, q), (-t, t), (-q, t), (-q, -t), (-t, -t)]
    return f"<path d='M{'L'.join(f'{x + a:.2f} {y + b:.2f}' for a, b in p)}z' {st}/>"


def ryad(n1, n2, y=0, hi=(), x0=0, dots=True, W=W, num=3.2, vidno=99999):
    """Фигуры n1…n2 в ряд с номерами над ними; hi — обведённые номера; vidno — последняя сплошная фигура."""
    s = ''
    for i, n in enumerate(range(n1, n2 + 1)):
        x = x0 + i * W + W / 2
        h = n in hi
        if h:
            s += rect(x - W / 2 + 0.6, y - 0.2, W - 1.2, 10.4, GOLD, 0.12, GOLD, 0.8, rx=1.5)
        s += figura(forma(n), COL[cvet(n)], x, y + 5, dash=n > vidno)
        s += txt(x, y - 2, n, GOLD if h else MUT, num, '700' if h else '400')
    if dots:
        s += txt(x0 + (n2 - n1 + 1) * W + 3, y + 6.2, '…', MUT, 4.6)
    return s


def opis(n1, n2): return ', '.join(f'{n} {cvet(n)} {forma(n)}' for n in range(n1, n2 + 1))


V = {}
R = 11          # фигур на рисунке условия
V['Вышивальная машина вышивает фигуры в один ряд на длинном полотне'] = fig(
    svg(ryad(1, R, W=8.8, num=3.6), R * 8.8 + 5, 10, 'Фигуры 1–11: ' + opis(1, R), mw=680, x=0, pad=1), 'Фигуры 1–11.')

# признаки по отдельности: ряд форм без цвета и ряд цветов без формы, скобки — целые периоды
L = 17
s = txt(L - 3, 6.2, 'форма', LAB, 3.6, anchor='end') + txt(L - 3, 27.2, 'цвет', LAB, 3.6, anchor='end')
for n in range(1, R + 1):
    x = L + (n - 1) * W + W / 2
    s += txt(x, -2, n, MUT, 3.2, '400') + figura(forma(n), INK, x, 5)
    s += rect(x - 3.4, 22.6, 6.8, 6.8, COL[cvet(n)], 0.85, COL[cvet(n)], 0.4, rx=1)
# Новый круг цветов начинается с двух красных подряд.
for n in (1, 7):
    s += rect(L + (n - 1) * W + 0.6, 21.2, 2 * W - 1.2, 9.6, None, stroke=GOLD, sw=0.55, rx=1)
for per, y in ((4, 11), (6, 31)):
    for j in range(R // per):
        s += brace(L + j * per * W + 1, L + (j + 1) * per * W - 1, y, per, up=False)
V['форма повторяется через 4 фигуры, а цвет через 6 фигур'] = fig(
    svg(s, L + R * W, 38, 'Формы повторяются через 4 фигуры, цвета через 6 фигур', mw=560, x=0),
    'Найди ромбы в верхнем ряду и пары красных в нижнем.')

s = ryad(1, 13, hi=(1, 13), vidno=R) + brace(W / 2, 12 * W + W / 2, 12.5, '12 фигур', up=False)
V['Фигура 13 — красный ромб, как фигура 1'] = fig(
    svg(s, 13 * W + 4, 20, 'Фигура 13 такая же, как фигура 1: красный ромб', mw=640), 'Фигуры 12 и 13 продолжают ряд.')

n0 = 12 * (105 // 12) + 1          # первая фигура неполного периода
s = ryad(1, 12, hi=(1,), dots=False) + ryad(n0, 105, y=25, hi=(n0,), dots=False)
xm = W / 2
s += arrow(xm, 11.6, xm, 19.3) + txt(xm + 2.5, 16.8, '+ 12 · 8', GOLD, 3.4, anchor='start')
V['фигуры 97–105 такие же, как фигуры 1–9'] = fig(
    svg(s, 12 * W, 36, 'Красный ромб в первом полном периоде — фигура 1, в неполном — фигура 97', mw=600),
    'Первый полный период и неполный период.')
save(V, 'T4p_glava_02', 'T4p_stranica.md')
