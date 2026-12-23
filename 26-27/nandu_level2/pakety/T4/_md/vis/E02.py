from ris import *
# Крепость: квадратная рамка из восьми башен; угловые p, q, s, x, средние t, r, b, l
D = 26
PT = {'p': (0, 0), 't': (D, 0), 'q': (2 * D, 0), 'r': (2 * D, D), 's': (2 * D, 2 * D),
      'b': (D, 2 * D), 'x': (0, 2 * D), 'l': (0, D)}
ED = [('p', 't'), ('t', 'q'), ('q', 'r'), ('r', 's'), ('s', 'b'), ('b', 'x'), ('x', 'l'), ('l', 'p')]
SQ = ('p', 'q', 's', 'x', 't', 'r', 'b', 'l')
G = {'p': 4, 'q': 1, 's': 5}
LOOPS = [('ptq', BLUE), ('qrs', GREEN), ('sbx', VIOLET), ('xlp', GOLD)]
VB = bbox(PT, 7, 6)
V = {}


def one(inner, label, cap):
    return fig(svg(inner, label=label, mw=250, vb=VB), cap)


V['Сколькими способами комендант может поднять пять остальных флагов'] = one(
    schema(PT, ED, given=G, sq=SQ), 'Крепость: восемь башен, флаги 4, 1 и 5 подняты', 'Крепость.')
V['Номер флага на пустой угловой башне обозначим x'] = one(
    schema(PT, ED, given=G, labels={k: k for k in 'trblx'}, hi=('x',), loops=LOOPS, sq=SQ),
    'Четыре стены обведены, пустая угловая башня x выделена', 'Четыре стены крепости.')
V['Флаг 5 нужен сразу на двух башнях, и флаг 6 тоже'] = one(
    schema(PT, ED, given=G, nums={'x': 2, 't': 7, 'r': 6, 'b': 5, 'l': 6}, sq=SQ,
           fill={'s': RED, 'b': RED, 'r': VIOLET, 'l': VIOLET}),
    'x = 2: флаги 5 и 6 повторяются', 'x = 2, S = 12.')
V['Номера 8, 7, 2, 3 разные'] = one(
    schema(PT, ED, given=G, nums={'x': 6, 't': 8, 'r': 7, 'b': 2, 'l': 3}, sq=SQ),
    'x = 6: все флаги подняты', 'x = 6, S = 13.')

if __name__ == '__main__':
    import re
    md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'glava_02.md')).read()
    pars = [re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', p)) for p in md.split('\n\n')
            if not p.startswith(('|', '```', '#'))]
    for k in V:
        assert sum(p.count(k) for p in pars) == 1, k
    assert min(math.dist(PT[i], PT[j]) for i in PT for j in PT if i < j) >= 2 * 7 + 4
    save(V, 'T4_glava_02')
