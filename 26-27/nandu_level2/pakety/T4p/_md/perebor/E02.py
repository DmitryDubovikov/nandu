"""Глава 2 учебника Т4′: ряд строится фигура за фигурой, формы и цвета берутся из очередей по кругу; без НОК и остатков."""
import os, re
from collections import deque
qf = deque(['ромб', 'крест', 'круг', 'крест'])
qc = deque(['красный', 'красный', 'синий', 'красный', 'синий', 'синий'])
N = 1200
R = [None]
for _ in range(N):
    R.append((qf[0], qc[0])); qf.rotate(-1); qc.rotate(-1)

# таблица текста (исходник учебника или черновик из T4P_SRC)
path = os.environ.get('T4P_SRC') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T4p_stranica.md')
md = open(path).read()
md = re.split(r'(?m)^## 2\. ', md)[1]
md = re.split(r'(?m)^## ', md)[0]
rows = re.findall(r'(?m)^\| (\d+) \| (\S+) \| (\S+) \|$', md)
assert [(int(a), (b, w)) for a, b, w in rows] == [(n, R[n]) for n in range(1, 12)]
cont = re.findall(r'(?m)^\| (\d+) \| (\S+), как у фигуры (\d+) \| (\S+), как у фигуры (\d+) \|$', md)
assert [int(q[0]) for q in cont] == [12, 13]
for a, f, i, w, j in cont:
    assert (f, w) == R[int(a)] == (R[int(i)][0], R[int(j)][1])


def sdvigi(f):
    """Сдвиги, при которых ряд признака f целиком совпадает с собой."""
    s = [f(v) for v in R[1:]]
    return [d for d in range(1, 100) if s[d:] == s[:-d]]


assert sdvigi(lambda v: v[0])[:4] == [4, 8, 12, 16]
assert sdvigi(lambda v: v[1])[:3] == [6, 12, 18]
both = sdvigi(lambda v: v)
assert both[:3] == [12, 24, 36]

# сравнение строк таблицы и общие числа двух списков
assert [R[n][0] for n in range(5, 9)] == [R[n][0] for n in range(1, 5)]
assert [R[n][1] for n in range(7, 12)] == [R[n][1] for n in range(1, 6)]
assert [d for d in range(1, 25) if d % 4 == 0] == [4, 8, 12, 16, 20, 24]
assert [d for d in range(1, 25) if d % 6 == 0] == [6, 12, 18, 24]
assert both == [d for d in range(1, 100) if d % 12 == 0]

# рисунок условия, 11 фигур: периоды признаков видны, повтор обоих признаков сразу не виден
def periody(s, m): return [p for p in range(1, m) if all(s[i] == s[i + p] for i in range(len(s) - p))]
assert periody([v[0] for v in R[1:12]], 11) == [4, 8]
assert periody([v[1] for v in R[1:12]], 11) == [6]
assert periody(R[1:12], 11) == []
print('сдвиги, до 10, не противоречащие 11 фигурам: форма', periody([v[0] for v in R[1:12]], 11),
      'цвет', periody([v[1] for v in R[1:12]], 11))

# а)
KR = ('ромб', 'красный')
nomera = [n for n in range(1, 106) if R[n] == KR]
assert nomera == [1, 13, 25, 37, 49, 61, 73, 85, 97] and len(nomera) == 9
assert [(n, R[n][1]) for n in range(1, 13) if R[n][0] == 'ромб'] == [(1, 'красный'), (5, 'синий'), (9, 'синий')]
assert R[97:106] == R[1:10] and R[1:10].count(KR) == 1
assert divmod(105, 12) == (8, 9) and 12 * 8 == 96 and 1 * 8 + 1 == 9


def lozh(p):
    """Счёт с периодом p: первые p фигур ряда повторены до 105."""
    return sum(R[(n - 1) % p + 1] == KR for n in range(1, 106))


assert (lozh(4), lozh(6), lozh(24), lozh(12)) == (27, 18, 9, 9)
# б) справа от разреза ряд идёт как с начала
cut = next(d for d in range(76, 200) if R[d + 1:] == R[1:N - d + 1])
assert cut == 84 and R[85] == R[1]
assert next(n for n in range(77, 200) if R[n] == R[1]) == 85
assert divmod(75, 12) == (6, 3) and 12 * 6 == 72 and 12 * 7 == 84
nxt = lambda p: next(m for m in range(76, 200) if m % p == 0)
assert (nxt(24), nxt(4), nxt(6)) == (96, 76, 78)
print('OK')
