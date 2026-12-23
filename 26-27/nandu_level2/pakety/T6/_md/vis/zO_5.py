# Рисунки T6-O-5: доска 3 × 3 с номерами клеток и схема ходов коня — круг.
from ris import *

c = 14
s = ''
for i in range(9):
    x, y = 1 + c * (i % 3), 1 + c * (i // 3)
    s += f"<rect x='{x}' y='{y}' width='{c}' height='{c}' fill='none' stroke='{INK}' stroke-width='0.5'/>"
    s += (f"<text x='{x + c / 2}' y='{y + c / 2 + 2}' fill='{LAB}' font-size='5.6' text-anchor='middle' "
          f"font-weight='700'>{i + 1}</text>")
board = (f"<svg viewBox='0 0 {3 * c + 2} {3 * c + 2}' role='img' aria-label='Доска 3 × 3, клетки пронумерованы от 1 до 9' "
         f"style='max-width:220px'>{s}</svg>")
S = Scheme(ring('16729438', 32, 32, 25), ['16', '67', '72', '29', '94', '43', '38', '81'])
V = {}
V['Как конь Авроры может обойти восемь крайних клеток?'] = fig(board, 'Доска 3 × 3.')
V['с клетки 1 идём на 6, потом на 7, 2, 9, 4, 3, 8 и снова на 1'] = fig(
    S.draw(mw=280, aria='Схема ходов коня: круг 1, 6, 7, 2, 9, 4, 3, 8'), 'Схема ходов коня: кружки — клетки, отрезки — ходы.')
save(V, 'T6-O-5')
