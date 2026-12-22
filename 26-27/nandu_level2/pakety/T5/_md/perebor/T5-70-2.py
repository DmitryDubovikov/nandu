"""T5-70-2, гирьки на трёх чашах: полный перебор 4^8 раскладок (чаша 1, 2, 3 или лишняя).
Необязательный аргумент: путь к md задачи, тогда сверяются все раскладки из текста."""
import re
import sys
from itertools import product

W = (1, 2, 4, 5, 6, 9, 10, 12)
S = sum(W)
allr = {}
for m in product(range(4), repeat=len(W)):
    b = [tuple(w for w, i in zip(W, m) if i == j) for j in range(4)]
    if b[0] and b[1] and b[2] and sum(b[0]) == sum(b[1]) == sum(b[2]):
        allr.setdefault(sum(b[0]), set()).add((tuple(sorted(b[:3])), b[3]))

print('сумма', S, '; 49 = 3 *', S // 3, '+', S % 3)
print('возможные x:', sorted(allr), 'всего', len(allr))
for x in range(1, S // 3 + 2):
    legche = [w for w in W if w < x]
    print(f'x={x}: раскладок {len(allr.get(x, ()))}, гирька x {"есть" if x in W else "нет"},'
          f' легче x {len(legche)}, нужно не меньше {4 if x in W else 6}')
print('лишние при x=16:', {l for _, l in allr[16]})

print('ловушка «все гирьки»:', sorted(x for x in allr if any(not l for _, l in allr[x])))
print('ловушка «все x между границами»:', max(allr) - min(allr) + 1)
print('ловушка «не больше двух гирек на чаше»:',
      sorted(x for x in allr if any(all(len(c) <= 2 for c in r) for r, _ in allr[x])))

if len(sys.argv) > 1:
    n = 0
    seen = set()
    for line in open(sys.argv[1], encoding='utf-8'):
        t = re.match(r'x = (\d+): (\(.*\))\s*$', line) or re.match(r'\| (\d+) \| (.*) \|\s*$', line)
        if not t:
            continue
        x = int(t[1])
        cells = re.findall(r'\(([^)]*)\)', t[2]) or t[2].split('|')[:3]
        r = tuple(sorted(tuple(sorted(map(int, re.findall(r'\d+', c)))) for c in cells))
        extra = tuple(w for w in W if all(w not in c for c in r))
        assert (r, extra) in allr[x], line
        if '|' in t[2] and '(' in t[2]:
            assert extra == tuple(map(int, re.findall(r'\d+', t[2].split('|')[3]))), line
        n += 1
        seen.add(x)
    assert seen == set(allr)
    print('раскладок в тексте сверено:', n, '; все x из ответа показаны')
