"""T4p-O-1, флажки у причала: верёвка строится целиком, флажок за флажком."""
import os, re
from itertools import cycle, islice
md = open(os.environ.get('T4P_SRC') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4p-O.md')).read()
md = re.search(r'## T4p-O-1 .*?(?=\n## |\Z)', md, re.S).group()

row = [''] + list(islice(cycle('КСКЖКСЖ'), 1000))                 # row[i] — цвет флажка i
assert '| цвет | ' + ' | '.join(row[1:17]) + ' |' in md
assert '| номер | ' + ' | '.join(map(str, range(1, 17))) + ' |' in md
# по шестнадцати флажкам рисунка узор короче 7 невозможен, а 7 подходит
assert [p for p in range(1, 10) if all(row[i] == row[i + p] for i in range(1, 17 - p))] == [7]
assert all(row[i] == row[i + 7] for i in range(1, 994))
n, x = divmod(1000, 7)
assert 1000 == 7 * n + x and row[1000] == row[x]
print('OK: флажок 1000 —', row[1000], f'(n = {n}, x = {x})')
