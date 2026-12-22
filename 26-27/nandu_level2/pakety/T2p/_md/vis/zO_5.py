"""T2p-O-5: прямоугольник BCDE и прямоугольные треугольники у двух его сторон. Координаты в см, y вверх."""
from ris import *
PT = {'A': (0, 0), 'B': (10, 0), 'C': (10, 16), 'D': (23, 16), 'E': (23, 0), 'F': (10, 28)}
f = Ris(PT, ['AE', 'BF', 'CD', 'DE', 'AC', 'AF', 'DF'], U=2.7, mw=340, off={'B': (0, 4.4), 'C': (3, 4.2), 'D': (3.2, 0)})
V = {'б) Чему равна площадь ABF?': f.uslovie(mw=320)}
s = f.poly('ABC', BLUE, .4) + f.line('B', 'C', RED, 1.3) + f.met('A', 'B', '10', 'n', BLUE)
s += f.met('B', 'C', '?', 'p', RED, 4, t=.4) + f.pryamoy('B', 'A', 'C') + f.txt((6.8, 3.6), '80', col=BLUE)
V['10 · BC : 2 = 80'] = f.risunok(s, f"В площади {cv(BLUE, 'ABC')} неизвестна одна длина: {cv(RED, 'BC')}.")
zapisat(V, __file__.replace('vis/zO_5.py', 'T2p-O-5.vis.json'))
