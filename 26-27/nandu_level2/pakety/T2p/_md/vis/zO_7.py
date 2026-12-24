"""T2p-O-7: прямоугольник ADEF в углу треугольника ABC. Координаты в кирпичах x, y вверх."""
from ris import *
PT = {'A': (0, 0), 'B': (12, 0), 'C': (0, 8), 'D': (3, 0), 'E': (3, 4), 'F': (0, 4)}
f = Ris(PT, ['AB', 'BC', 'CA', 'DE', 'EF', 'EB'], U=6, mw=400, off={'E': (3, -1.4), 'F': (-3.2, 1.2), 'D': (0, 4.4)})
V = {'б) Чему равна площадь DBE?': f.uslovie(mw=380)}
G = f.setka(0, 0, 12, 8)
s = f.poly('ADEF', BLUE, .4) + ''.join(f.zas((i, 0)) for i in range(13))
s += f.line('A', (1, 0), GOLD, 1.6) + f.txt((.5, 0), 'x', 0, 4.4)
s += f.met('F', 'E', '3x', 'v', BLUE, t=.45) + f.met('D', 'E', '4x', 'p', BLUE, t=.35)
s += f.razmer('A', 'B', '12x', 9)
(xa, ya), (_, yc) = f.xy('A'), f.xy('C')
X = xa - 9
s += f"<line x1='{X}' y1='{ya}' x2='{X}' y2='{yc}' stroke='{GOLD}' stroke-width='0.5'/>" + ''.join(
    f"<line x1='{X - 1}' y1='{y}' x2='{X + 1}' y2='{y}' stroke='{GOLD}' stroke-width='0.5'/>" for y in (ya, yc))
s += f"<text x='{X - 1.6}' y='{(ya + yc) / 2 + 1}' fill='{GOLD}' font-size='3.2' text-anchor='end' font-weight='600'>8x</text>"
f.pole = 17
V['2 · (3x + 4x) = 56'] = f.risunok(s, f"{cv(GOLD, 'x')} = AB : 12, периметр {cv(BLUE, 'ADEF')} в кирпичах.", fon=G, mw=470)
zapisat(V, __file__.replace('vis/zO_7.py', 'T2p-O-7.vis.json'))
