"""T2p-O-6: равные прямоугольные треугольники ABC и DEF на одной прямой. Координаты в см, y вверх."""
from ris import *
PT = {'A': (0, 0), 'B': (15, 0), 'C': (15, 20), 'D': (11, 0), 'E': (26, 0), 'F': (26, 20)}
f = Ris(PT, ['AE', 'BC', 'CF', 'EF', 'AC', 'DF'], U=3, mw=400, off={'B': (0, 4.4), 'D': (0, 4.4), 'C': (0, -2.2)})
V = {'б) Чему равна площадь AEFC?': f.uslovie(mw=380)}
s = f.poly('ABC', BLUE, .28) + f.poly('DEF', GREEN, .28)
s += f.razmer('A', 'B', 'AB', 8, BLUE) + f.razmer('D', 'E', 'DE = AB', 16, GREEN) + f.met('D', 'B', '4', 'v', GOLD) + f.line('D', 'B', GOLD, 1.4)
V['2 · AB − 4 = 26'] = f.risunok(s, f"{cv(BLUE, 'AB')} и {cv(GREEN, 'DE')} вместе покрывают AE, отрезок {cv(GOLD, 'DB')} входит в оба.", niz=12)
zapisat(V, __file__.replace('vis/zO_6.py', 'T2p-O-6.vis.json'))
