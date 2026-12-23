"""T4p-O-2, фонари на набережной: ряд строится целиком по двум кругам условия, жёлтые шары считаются по одному."""
import os, re
from itertools import cycle, islice
from math import lcm
md = open(os.environ.get('T4P_SRC') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T4p-O.md')).read()
md = re.search(r'## T4p-O-2 .*?(?=\n## |\Z)', md, re.S).group()

L = 1200
st = list(islice(cycle(['жёлтое', 'белое', 'зелёное', 'белое']), L))
pl = list(islice(cycle('шар куб шар шар конус куб шар конус куб конус'.split()), L))
per = lambda s: next(p for p in range(1, L // 2) if all(s[i] == s[i + p] for i in range(L - p)))
rows = re.findall(r'^\| (\d+) \| (\S+) \| (\S+) \|$', md, re.M)
assert rows == [(str(i + 1), st[i], pl[i]) for i in range(12)]
both = [a == 'жёлтое' and b == 'шар' for a, b in zip(st, pl)]
assert (per(st), per(pl), per(list(zip(st, pl))), lcm(4, 10)) == (4, 10, 20, 20)
assert per(both) == 20                                            # короче 20 не повторяются и сами жёлтые шары
N = sum(both[:300])
assert N == sum(both[:20]) * (300 // 20) and 300 % 20 == 0
print('OK: жёлтых шаров среди 300 —', N, '; среди первых 20 —', [i + 1 for i in range(20) if both[i]])
