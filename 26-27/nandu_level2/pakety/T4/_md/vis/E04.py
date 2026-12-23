from ris import *
import re
# «Г»: угловая плитка x, вправо короткая дорожка (x, l, r), вниз длинная (x, t, m, b)
G = 19
PT = {'x': (0, 0), 'l': (G, 0), 'r': (2 * G, 0), 't': (0, G), 'm': (0, 2 * G), 'b': (0, 3 * G)}
ED = [('x', 'l'), ('l', 'r'), ('x', 't'), ('t', 'm'), ('m', 'b')]
SQ = tuple(PT)
LET = {k: k for k in PT}
V = {}
V['Сколькими способами Инес может расписать плитки? Объясни, как ты их считал.'] = fig(
    svg(schema(PT, ED, sq=SQ), PT, 'Две дорожки из плиток с общей угловой плиткой', 230),
    'Короткая дорожка идёт вправо, длинная вниз.')
V['какое число на какой плитке x, l, r, t, m и b; чисел шесть, плиток шесть'] = fig(
    svg(schema(PT, ED, sq=SQ, labels=LET, loops=[(('x', 'l', 'r'), BLUE), (('x', 't', 'm', 'b'), GREEN)]),
        PT, 'Буквы плиток, две дорожки обведены', 230),
    'Буквы плиток: короткая дорожка синяя, длинная зелёная.')
V['l · r = t · m · b'] = fig(
    svg(schema(PT, ED, sq=SQ, labels=LET, hi=('x',), fill={'x': GOLD},
               loops=[(('l', 'r'), BLUE), (('t', 'm', 'b'), GREEN)]),
        PT, 'Общая плитка x выделена, обведены пара l, r и тройка t, m, b', 230),
    'Общая плитка x, пара l, r и тройка t, m, b.')
V['На плитках l и r стоят 2 и 6, на плитках t, m и b стоят 1, 3 и 4 ⇒ на плитке x стоит оставшееся число 8.'] = fig(
    svg(schema(PT, ED, sq=SQ, nums={'x': 8, 'l': 2, 'r': 6, 't': 1, 'm': 3, 'b': 4},
               hi=('x',), fill={'x': GOLD}, loops=[(('l', 'r'), BLUE), (('t', 'm', 'b'), GREEN)]),
        PT, 'Один из способов мира с парой 2 и 6', 230),
    'Одна расстановка: 2 · 6 = 1 · 3 · 4, на общей плитке 8.')

# буквы плиток — прямым шрифтом с хвостиком у l: курсивная l читается как «/», прямая без засечек — как «|»
for k in V:
    V[k] = V[k].replace("font-style='italic'", "style='font-family:ui-monospace,Menlo,monospace'")

# проверки: места не налезают, каждый ключ — ровно в одном обычном абзаце главы
P = list(PT.values())
assert min(math.dist(p, q) for i, p in enumerate(P) for q in P[:i]) >= 2 * 7 + 4
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'T4_stranica.md')).read()
par = [norm(p) for p in re.sub(r'```.*?```', '', src, flags=re.S).split('\n\n') if p[:1] not in '|#-']
for k in V:
    assert norm(k) == k and sum(p.count(k) for p in par) == 1 and norm(src).count(k) == 1, k
save(V, 'T4_glava_04')
