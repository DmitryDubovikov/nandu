"""Глава 6 Т1‴: грядка 80 м² и квадратная клумба, заборы вместе 52 м. Полный перебор и сверка с текстом."""
S, F = 80, 52
R = range(1, 201)
sol = [(l, w, x) for l in R for w in R if l > w and l * w == S for x in R if 2 * (l + w) + 4 * x == F]
print('решения (l, w, x):', sorted(sol, reverse=True))
assert sorted(sol) == [(10, 8, 4), (20, 4, 1)]

# рамка: граница w и таблица пар
assert 8 * 8 < S < 9 * 9
row = [S // w if S % w == 0 else None for w in range(1, 9)]
assert row == [80, 40, None, 20, 16, None, None, 10]
pairs = [(l, w) for w in R for l in R if l > w and l * w == S]
assert pairs == [(80, 1), (40, 2), (20, 4), (16, 5), (10, 8)]

# таблица подстановки: l, w, l + w, 2x, x (None — не подходит)
tab = [(80, 1, 81, -55, None), (40, 2, 42, -16, None), (20, 4, 24, 2, 1), (16, 5, 21, 5, None), (10, 8, 18, 8, 4)]
assert len(pairs) == len(tab)
for (l, w), t in zip(pairs, tab):
    d = F // 2 - (l + w)
    assert t == (l, w, l + w, d, d // 2 if d > 0 and d % 2 == 0 else None)
    print(t)

# ловушки
assert (F / 2 - (16 + 5)) / 2 == 2.5
assert [(l, w, x) for l, w in pairs for x in R if l + w + 4 * x == F] == [(20, 4, 7)]

# крючок, правило и строка «Боевые задачи» — как в priemy.md
import os, sys
if len(sys.argv) > 1:
    g = open(sys.argv[1]).read()
    p = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'priemy.md')).read()
    sec = p.split('### 6. ')[1].split('\n## ')[0].split('\n### ')[0].strip().replace(' ⟲ (Т2′, гл. 13)', '')
    assert g.startswith('## 6. ' + sec + '\n\n**Условие.**')
    assert ':::priem ' + sec.split('\n')[0] + '\n' in g
    print('крючок и правило совпадают с priemy.md')
print('всё сошлось')
