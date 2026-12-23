from ris import *
# Шесть причалов по кругу вокруг озера; красный слева, синий справа (напротив)
RAD = 27
NAMES = ['b', 'p1', 'p2', 'r', 'p3', 'p4']
PT = {n: (RAD * math.cos(math.radians(60 * i)), RAD * math.sin(math.radians(60 * i))) for i, n in enumerate(NAMES)}
ED = [(NAMES[i], NAMES[(i + 1) % 6]) for i in range(6)]
lake = ring(0, 0, 14, BLUE, 0.5, 0.5, 0.10) + txt(0, 1.6, 'озеро', MUT, 4.6, '400', style='italic')
over = (txt(PT['r'][0] - 9.5, 1.6, 'красный', LAB, 4.6, '400', 'end')
        + txt(PT['b'][0] + 9.5, 1.6, 'синий', LAB, 4.6, '400', 'start'))
s = schema(PT, ED, fill={'r': RED, 'b': BLUE}, under=lake, over=over)
V = {'Сколькими способами Хулиан может написать числа на шести причалах': fig(
    svg(s, label='Шесть причалов по кругу вокруг озера, красный напротив синего', mw=360,
        vb=(-60, -35, 120, 70)), 'Причалы и дорожки между ними.')}

if __name__ == '__main__':
    import re
    md = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'glavy', 'T4-O-5.md')).read()
    pars = [re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', p)) for p in md.split('\n\n')
            if not p.startswith(('|', '```', '#'))]
    for k in V:
        assert sum(p.count(k) for p in pars) == 1, k
    assert all(math.dist(PT[p], PT[q]) >= 2 * 7 + 4 for p, q in ED)
    assert RAD * math.cos(math.radians(30)) - 14 > 2 and RAD - 7 - 14 > 2   # озеро не касается дорожек и причалов
    save(V, 'T4-O-5')
