"""T4p-O-3, рамки в музее: стена строится целиком, рамка за рамкой, до рамки 2000."""
import os, re
md = open(os.environ.get('T4P_SRC') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4p-O.md')).read()
md = re.search(r'## T4p-O-3 .*?(?=\n## |\Z)', md, re.S).group()

pos, cols, num, x = {}, {}, 0, 0
while num < 2000:
    x += 1
    for r in ((1, 3, 5) if x % 3 == 0 else (1, 2, 3, 4, 5)):
        num += 1
        pos[num] = (r, x)
        cols.setdefault(x, []).append((r, num))
j = lambda t: ', '.join(map(str, t))
rows = re.findall(r'^\| (\d+) \| ([\d, ]+) \| ([\d, ]+) \|$', md, re.M)
assert rows == [(str(c), j(r for r, _ in cols[c]), j(v for _, v in cols[c])) for c in range(1, 7)]
for v in range(1, 1980):                                          # рост 13 за 3 столбца, строка та же
    assert pos[v + 13] == (pos[v][0], pos[v][1] + 3)
n, v = divmod(777, 13)
assert 1 <= v <= 13 and pos[v][1] <= 3
assert pos[777] == (pos[v][0], pos[v][1] + 3 * n)
print(f'OK: рамка 777 — строка {pos[777][0]}, столбец {pos[777][1]} (n = {n}, v = {v}, место v — {pos[v]})')
