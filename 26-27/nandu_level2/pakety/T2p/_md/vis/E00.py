"""К ритуалу. Длины в сантиметрах, площадь одной клетки 1 см²."""
import os
from ris import *

f = Ris({'A': (0, 0), 'B': (6, 0), 'C': (6, 4), 'D': (0, 4)}, ['AB', 'BC', 'CD', 'DA', 'AC'], U=10, mw=380)
V = {'Чему равны периметр ABCD и площадь треугольника ABC?': f.uslovie()}
s = f.poly('ABC', BLUE, .4) + f.poly('ACD', GREEN, .23)
s += f.met('A', 'B', '6 см', 'n', BLUE) + f.met('B', 'C', '4 см', 'p', BLUE)
s += f.pryamoy('B', 'A', 'C') + f.pryamoy('D', 'C', 'A')
V['Диагональ AC делит прямоугольник на два равных треугольника.'] = f.risunok(
    s, f"Каждый из треугольников {cv(BLUE, 'ABC')} и {cv(GREEN, 'ACD')} занимает столько же места, сколько 12 целых клеток.",
    label="Прямоугольник из четырёх рядов по шесть квадратов с диагональю AC", fon=f.setka(0, 0, 6, 4, MUT, .25))
zapisat(V, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T2p_glava_00.vis.json'))
