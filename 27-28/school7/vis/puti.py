#!/usr/bin/env python3
"""Иллюстрации учебника «Кратчайшие пути и сети дорог» (7 класс, 3) → math7_3_puti_uchebnik.vis.json (пишется целиком).

Дороги и длины читаются из MD, расстояния и сеть считаются здесь: рисунок не может разойтись с текстом.
Анимации — волна, муравьи, подсчёт путей, рост сети кабелей и росчерк с кольцом.

Запуск: python3 27-28/school7/vis/puti.py
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, '26-27', 'school6', 'vis'))
import common
from common import (svg, fig, g, line, row, dot, circle, rect, arrow_defs_p,
                    GOLD, BLUE, GREEN, RED, VIOLET, CYAN, GREY, INK, MUTED, DARK)

MDP = os.path.join(HERE, '..', 'math7_3_puti_uchebnik.md')
VIS = os.path.join(HERE, '..', 'math7_3_puti_uchebnik.vis.json')
MD = open(MDP).read()
BG = '#131923'


def t(x, y, s, fill=MUTED, size=16, *a, **k):
    return common.t(round(x, 1), round(y, 1), s, fill, size, *a, **k)


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', s)).strip()


def need(*ss):
    for s in ss:
        assert s in MD, f'нет в MD: {s!r}'


def roads(s):
    need(s)
    return {a + b: int(w or 1) for a, b, w in re.findall(r'([А-Я])–([А-Я])(?: (\d+))?', s)}


def node(p, name, col=MUTED, fill=BG, r=16, ink=INK, sw=2.2):
    return circle(*p, r, col, sw, fill) + t(p[0], p[1] + 6, name, ink, 17, weight=700)


def solid(p, name, col):
    return node(p, name, col, col, ink=DARK)


def edge(P, e, col='#4a5a70', sw=2.4, extra=''):
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    return line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), col, sw, extra)


def wlab(P, e, w, col=INK, k=0.5, size=16):
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    x, y = x1 + (x2 - x1) * k, y1 + (y2 - y1) * k
    hw = 6 + 4.6 * len(str(w))
    return rect(round(x - hw, 1), round(y - 11, 1), 2 * hw, 22, BG, 'none', 0, 5) + t(x, y + 6, w, col, size, weight=600)


def graph(P, E, hi=None, nodes=None, weights=True, dim=False, wk=None):
    """Граф целиком: hi = {ребро: (цвет, толщина)}, nodes = {вершина: цвет заливки}, wk — сдвиг подписи ребра."""
    hi, nodes, wk = hi or {}, nodes or {}, wk or {}
    b = [edge(P, e, *(hi.get(e, ('#33404f' if dim else '#4a5a70', 2.4)))) for e in sorted(E, key=lambda e: e in hi)]
    if weights:
        b += [wlab(P, e, w, hi[e][0] if e in hi else (MUTED if dim else INK), wk.get(e, 0.5)) for e, w in E.items()]
    b += [solid(p, v, nodes[v]) if v in nodes else node(p, v) for v, p in P.items()]
    return ''.join(b)


def dists(E, s='А'):
    D = {s: 0}
    for _ in range(len({v for e in E for v in e}) - 1):
        for e, w in E.items():
            for a, b in (e, e[::-1]):
                if a in D and D[a] + w < D.get(b, math.inf):
                    D[b] = D[a] + w
    return D


VAL = roads('А–Б 6, А–В 11, Б–В 4, Б–Г 1, Б–Д 13, В–Г 2, В–Е 7, Г–Д 3, Г–Е 8, Г–Ж 14, Д–Ж 10, Е–Ж 9')
VP = {'А': (34, 134), 'Б': (128, 44), 'В': (128, 224), 'Г': (226, 134), 'Д': (330, 44), 'Е': (330, 224), 'Ж': (424, 134)}
VD = dists(VAL)
assert VD == dict(А=0, Б=6, В=9, Г=7, Д=10, Е=15, Ж=20)


def key(P, v, s, col, dy=None):
    """Пометка у вершины: над верхними, под нижними."""
    x, y = P[v]
    up = y < 100 if dy is None else dy < 0
    return t(x, y - 24 if up else y + 36, s, col, 17, weight=700)


# ——— введение ———

def v_vvod():
    E = roads('А–Б 2, А–В 9, Б–В 4, В–Г 3')
    P = {'А': (40, 120), 'Б': (150, 40), 'В': (260, 120), 'Г': (380, 120)}
    return fig(svg(420, 160, graph(P, E, {'АБ': (GREEN, 4), 'БВ': (GREEN, 4)}), maxw=420),
               'Зелёный путь из двух дорог короче одной дороги А–В.')


# ——— глава 1 ———

AIR = roads('А–Б, А–В, А–Г, Б–В, Б–Д, Г–Е, Д–Е, Д–Ж, Е–З, Ж–З, Ж–И, З–И')
AP = {'А': (34, 120), 'Б': (124, 48), 'В': (124, 128), 'Г': (124, 206), 'Д': (226, 48), 'Е': (226, 206),
      'Ж': (328, 48), 'З': (328, 206), 'И': (424, 128)}


def v_reisy():
    return fig(svg(456, 240, graph(AP, AIR, weights=False), maxw=460))


def v_volny():
    need('| 2 | Д, Е | Д из Б, Е из Г |')
    D = dists(AIR)
    cols = [GOLD, BLUE, CYAN, VIOLET, GREEN]
    b = [edge(AP, e) for e in AIR]
    for e in AIR:
        lo, hi = sorted(D[v] for v in e)
        if lo != hi:
            assert hi == lo + 1
            b.append(g('fi', 0.3 + hi, edge(AP, e, cols[hi], 4)))
    for v, (x, y) in AP.items():
        k = D[v]
        dy = 36 if v in 'ГЕЗ' else 38 if v == 'В' else -24
        b.append(circle(x, y, 16, MUTED, 2.2, BG))
        b.append(g('fi', 0.3 + k, circle(x, y, 16, cols[k], 3, '#213244')
                   + t(x, y + dy, k, cols[k], 18, weight=700)))
        assert 18 <= y + dy <= 248
        b.append(t(x, y + 6, v, INK, 17, weight=700))


    return fig(svg(460, 256, ''.join(b), maxw=460),
               'Цвет — номер волны. Серые линии соединяют аэропорты одной волны. Перелёт по такой линии не увеличивает номер волны.', fx=True)


def v_kalk():
    need('| 3 | 16 и 5 |', '| 4 | 32, 13 и 10 |')
    P = {2: (30, 110), 4: (118, 110), 8: (208, 64), 1: (208, 166), 16: (300, 34), 5: (300, 112), 32: (400, 24), 13: (400, 78), 10: (400, 140)}
    A = [(2, 4, 'x'), (4, 8, 'x'), (4, 1, 'm'), (8, 16, 'x'), (8, 5, 'm'), (16, 32, 'x'), (16, 13, 'm'), (5, 10, 'x')]
    assert all(b == (a * 2 if o == 'x' else a - 3) for a, b, o in A)
    way = {(2, 4), (4, 8), (8, 5), (5, 10)}
    b = [arrow_defs_p('p1k', [MUTED, GREEN])]
    for a, c, o in A:
        (x1, y1), (x2, y2) = P[a], P[c]
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        on = (a, c) in way
        b.append(line(round(x1 + ux * 20, 1), round(y1 + uy * 20, 1), round(x2 - ux * 25, 1), round(y2 - uy * 25, 1),
                      GREEN if on else MUTED, 2.2 if on else 1.8, f" marker-end='url(#p1k{int(on)})'"))
        up = uy <= 0.05
        b.append(t((x1 + x2) / 2 - (8 if abs(uy) > 0.05 else 2), (y1 + y2) / 2 + (-11 if up else 24), '× 2' if o == 'x' else '− 3', GREEN if on else MUTED, 14))
    for v, p in P.items():
        b.append(solid(p, v, GREEN if v in (2, 4, 8, 5, 10) else MUTED))
    for k, x in enumerate((30, 118, 208, 300, 400)):
        b.append(t(x, 212, k, MUTED, 15))
    b.append(t(214, 234, 'нажатий', MUTED, 14))
    return fig(svg(440, 242, ''.join(b), maxw=460), 'Показаны только переходы к новым числам. Зелёные стрелки ведут от 2 до 10.')


# ——— глава 2 ———

def v_dolina():
    return fig(svg(456, 262, graph(VP, VAL), maxw=460))


def v_muravi():
    need('Каждый пробегает 1 км в минуту')
    q, T = 0.5, 9                               # секунд на километр; останавливаемся на 9-й минуте: ответ задачи не выдаём
    b = [''.join(edge(VP, e, '#33404f', 2.4) for e in VAL)]
    for e, w in VAL.items():
        du, dv = VD[e[0]], VD[e[1]]
        x = (dv - du + w) / 2                   # где встречаются муравьи, бегущие с двух концов
        for a, c, d0, ln in ((e[0], e[1], du, x), (e[1], e[0], dv, w - x)):
            ln = min(ln, T - d0)
            if ln <= 0:
                continue
            (x1, y1), (x2, y2) = VP[a], VP[c]
            k = ln / w
            b.append(f"<line x1='{x1}' y1='{y1}' x2='{x1 + (x2 - x1) * k:.1f}' y2='{y1 + (y2 - y1) * k:.1f}' stroke='{GOLD}' "
                     f"stroke-width='4' pathLength='100' class='dr' style='--d:{d0 * q:.2f}s;--dur:{ln * q:.2f}s;animation-timing-function:linear!important'/>")
    b += [wlab(VP, e, w) for e, w in VAL.items()]
    for v, p in VP.items():
        b.append(circle(*p, 16, MUTED, 2.2, BG))
        if VD[v] <= T:
            b.append(g('fi', round(VD[v] * q, 2), circle(*p, 16, GREEN, 3, '#18372f') + key(VP, v, VD[v], GREEN)))
        b.append(t(p[0], p[1] + 6, v, INK, 17, weight=700))
    return fig(svg(456, 270, ''.join(b), maxw=460),
               'Первые 9 минут. Зелёное число — минута, когда прибежал первый муравей.', fx=True)


def v_granica():
    need('когда закрыты А, Б и Г, а открыты В 9, Д 10, Е 15, Ж 21')
    cl, op = {'А': 0, 'Б': 6, 'Г': 7}, {'В': 9, 'Д': 10, 'Е': 15, 'Ж': 21}
    exits = {e: (BLUE, 3) for e in VAL if (e[0] in cl) != (e[1] in cl)}
    assert len(exits) == 7 and all(VD[v] == d for v, d in cl.items())
    assert all(d == min(cl[u] + VAL[e] for e in exits if v in e for u in e if u in cl)
               for v, d in op.items())
    exits['ВГ'] = (GOLD, 4)
    b = [graph(VP, VAL, hi=exits, nodes={**{v: GREEN for v in cl}, **{v: BLUE for v in op}, 'В': GOLD}, dim=True)]
    for v, s in {**cl, **op}.items():
        col = GREEN if v in cl else GOLD if v == 'В' else BLUE
        b.append(key(VP, v, s, col))
    return fig(svg(456, 270, ''.join(b), maxw=460),
               'Зелёные сёла закрыты. Цветом выделены все семь выходов из них. Жёлтый выход даёт наименьшую сумму.')


# ——— глава 3 ———

def v_nazad():
    need('**Ответ на задачу:** А–Б–Г–Д–Ж.')
    way = {'АБ', 'БГ', 'ГД', 'ДЖ'}
    assert sum(VAL[e] for e in way) == VD['Ж']
    b = [graph(VP, VAL, {e: (GREEN, 5) for e in way}, {v: GREEN for v in 'АБГДЖ'}, dim=True)]
    b += [key(VP, v, VD[v], GREEN if v in 'АБГДЖ' else MUTED) for v in VP]
    return fig(svg(456, 270, ''.join(b), maxw=460), 'Числа у сёл — пометки. Вдоль зелёного пути сложение сходится на каждой дороге.')


BUH = roads('А–Б 4, А–В 6, Б–В 2, Б–Г 5, В–Г 3, В–Д 4, Г–Д 6, Г–Е 2, Д–Е 1')
BP = {'А': (34, 134), 'Б': (140, 44), 'В': (140, 224), 'Г': (290, 44), 'Д': (290, 224), 'Е': (404, 134)}


def v_buhty():
    return fig(svg(440, 262, graph(BP, BUH), maxw=440))


def v_skolko():
    need('Путей `3 + 2 = 5`')
    D = dists(BUH)
    fit = {}
    for e, w in BUH.items():
        for a, c in (e, e[::-1]):
            if D[a] + w == D[c]:
                fit.setdefault(c, []).append(a)
    cnt = {'А': 1}
    for v in sorted(D, key=D.get)[1:]:
        cnt[v] = sum(cnt[u] for u in fit[v])
    assert [cnt[v] for v in 'БВГДЕ'] == [1, 2, 3, 2, 5]
    order = sorted(D, key=D.get)
    b = [arrow_defs_p('p3s', [GREEN])]
    for e in BUH:
        a, c = (e if e[0] in fit.get(e[1], []) else e[::-1])
        if a not in fit.get(c, []):
            b.append(edge(BP, e, '#708399', 2.2, " stroke-dasharray='5 6'"))
            continue
        b.append(edge(BP, e, '#415164'))
        (x1, y1), (x2, y2) = BP[a], BP[c]
        L = math.hypot(x2 - x1, y2 - y1)
        arr = line(x1, y1, round(x2 - (x2 - x1) / L * 25, 1), round(y2 - (y2 - y1) / L * 25, 1),
                   GREEN, 2.8, " marker-end='url(#p3s0)'")
        b.append(g('fi', order.index(c) - 0.5, arr))
    b += [wlab(BP, e, w, k=0.47) for e, w in BUH.items()]
    for v, p in BP.items():
        b.append(node(p, v, GREEN))
        x, y = p
        y += -28 if v in 'БГ' else 40
        n = cnt[v]
        label = f'{n} путь' if n == 1 else f'{n} пути' if n < 5 else f'{n} путей'
        if v in 'АЕ':
            y += 14
            b.append(t(x, p[1] - 40, f'{D[v]} км', BLUE, 16, weight=700))
        else:
            b.append(t(x - 36, y, f'{D[v]} км', BLUE, 16, weight=700))
            x += 28
        b.append(g('fi', order.index(v), t(x, y, label, GOLD, 16, weight=700)))
    return fig(svg(440, 276, ''.join(b), maxw=460), 'Синим показаны расстояния, жёлтым — числа путей. Стрелка разрешает прибавить все пути из той бухты, откуда она вышла.', fx=True)


# ——— глава 4 ———

NET = ['БГ', 'ВГ', 'ГД', 'АБ', 'ВЕ', 'ЕЖ']


def v_set():
    need('`1 + 2 + 3 + 6 + 7 + 9 = 28`')
    assert sum(VAL[e] for e in NET) == 28
    seq = sorted(VAL, key=VAL.get)[:8]
    assert [e for e in seq if e not in ('БВ', 'ГЕ')] == NET
    b = [''.join(edge(VP, e, '#33404f') for e in VAL)]
    for k, e in enumerate(seq):
        ok_ = e in NET
        b.append(g('fi', round(0.3 + 0.65 * k, 2), edge(VP, e, GREEN if ok_ else RED, 5 if ok_ else 2.6, '' if ok_ else " stroke-dasharray='6 6'")))
    b += [wlab(VP, e, w) for e, w in VAL.items()]
    b += [node(p, v) for v, p in VP.items()]
    return fig(svg(456, 262, ''.join(b), maxw=460), 'Зелёные дороги взяты, красные замкнули бы цикл.', fx=True)


def v_dve_seti():
    need('`6 + 1 + 2 + 3 + 8 + 10 = 30`')
    P = {v: (18 + (x - 34) * 0.62, 24 + (y - 44) * 0.8) for v, (x, y) in VP.items()}
    out = []
    for es, col, cap in ((NET, GREEN, 'самая дешёвая сеть: 28 км'), (['АБ', 'БГ', 'ВГ', 'ГД', 'ГЕ', 'ДЖ'], GOLD, 'пути из А: 30 км')):
        s = sum(VAL[e] for e in es)
        assert str(s) in cap
        b = [edge(P, e, '#2b3644', 1.6) for e in VAL if e not in es] + [edge(P, e, col, 4) for e in es]
        b += [wlab(P, e, VAL[e], col, size=15) for e in es] + [node(p, v, r=14) for v, p in P.items()]
        b.append(t(138, 212, cap, col, 16, weight=600))
        out.append(svg(280, 222, ''.join(b), maxw=300))
    return fig(row(*out, gap=14))


# ——— глава 5 ———

def v_mosty():
    need('`2 + 2 + 1 = 5`', '`1 + 1 + 1 = 3`')
    P = {'С': (120, 36), 'О': (120, 130), 'Ю': (120, 224), 'В': (300, 130)}
    b = []
    for a in 'СЮ':
        (x1, y1), (x2, y2) = P['О'], P[a]
        for s in (-34, 34):
            b.append(f"<path d='M{x1},{y1} Q{x1 + s},{(y1 + y2) / 2} {x2},{y2}' fill='none' stroke='{BLUE}' stroke-width='3.4'/>")
    b += [edge(P, e, BLUE, 3.4) for e in ('ОВ', 'СВ', 'ЮВ')]
    b += [solid(p, v, GOLD) for v, p in P.items()]
    b += [t(84, 136, 5, GOLD, 19, weight=700), t(84, 42, 3, GOLD, 19, weight=700), t(84, 230, 3, GOLD, 19, weight=700), t(334, 136, 3, GOLD, 19, weight=700)]
    return fig(svg(370, 260, ''.join(b), maxw=380), 'Синие линии — мосты, числа — степени.')


FP = {'А': (40, 40), 'Б': (40, 180), 'В': (170, 40), 'Г': (170, 180), 'Д': (300, 40), 'Е': (300, 180)}
FE = roads('А–Б, А–В, Б–В, Б–Г, В–Г, Г–Д, Г–Е, Д–Е')


def v_figura():
    return fig(svg(340, 220, graph(FP, FE, {e: (INK, 3) for e in FE}, weights=False), maxw=340))


def v_kolco():
    need('Б–А–В–**Г–Д–Е–Г**–Б–В')
    walk = 'БАВГДЕГБВ'
    seen, b = set(), [arrow_defs_p('p5k', [BLUE, GOLD])]
    b += [edge(FP, e, '#495a70') for e in FE]
    for k in range(8):
        a, c = walk[k], walk[k + 1]
        seen.add(frozenset(a + c))
        ring = 3 <= k <= 5
        (x1, y1), (x2, y2) = FP[a], FP[c]
        L = math.hypot(x2 - x1, y2 - y1)
        col = GOLD if ring else BLUE
        arrow = line(x1, y1, round(x2 - (x2 - x1) / L * 25, 1), round(y2 - (y2 - y1) / L * 25, 1),
                     col, 2.8, f" marker-end='url(#p5k{int(ring)})'")
        label = wlab(FP, a + c, k + 1, col, 0.44)
        b.append(g('fi', round(0.25 + k * 0.70, 2), arrow + label))
    assert seen == {frozenset(e) for e in FE} and len(seen) == len(walk) - 1
    b += [solid(p, v, GREEN) if v in 'БВ' else node(p, v) for v, p in FP.items()]
    return fig(svg(340, 220, ''.join(b), maxw=340),
               'Номера — порядок линий. На шаге 3 мы пришли в Г, на шаге 6 вернулись в Г и можем продолжить синий путь.', fx=True)


# ——— глава 6 ———

PE = roads('А–Б 3, Б–В 4, А–Г 5, В–Г 6, А–В 9')
PP = {'А': (40, 120), 'Б': (190, 34), 'В': (340, 120), 'Г': (190, 206)}


def par(P, e, col, off=7):
    """Вторая линия рядом с дорогой — повтор."""
    (x1, y1), (x2, y2) = P[e[0]], P[e[1]]
    L = math.hypot(x2 - x1, y2 - y1)
    nx, ny = -(y2 - y1) / L * off, (x2 - x1) / L * off
    return line(round(x1 + nx, 1), round(y1 + ny, 1), round(x2 + nx, 1), round(y2 + ny, 1), col, 3.2)


def v_pochta():
    return fig(svg(380, 240, graph(PP, PE, nodes={'А': GOLD, 'В': GOLD}), maxw=380), 'Жёлтые перекрёстки — с нечётной степенью.')


def v_povtor():
    need('`27 + 7 = 34`')
    b = [edge(PP, e) for e in PE] + [par(PP, e, GREEN) for e in ('АБ', 'БВ')]
    b += [wlab(PP, e, w, GREEN if e in ('АБ', 'БВ') else INK) for e, w in PE.items()]
    b += [node(p, v) for v, p in PP.items()]
    for v, s, x, y in (('А', '3 + 1', 40, 160), ('Б', '2 + 2', 240, 28), ('В', '3 + 1', 340, 160), ('Г', '2', 224, 212)):
        b.append(t(x, y, s, GREEN if '+' in s else MUTED, 16, weight=700))
    return fig(svg(380, 240, ''.join(b), maxw=380), 'Зелёные линии — повтор. У вершин подписаны степени: теперь все чётные.')


def v_sneg():
    need('| Г с Д, Е с Ж | 3 и 9 | 12 |')
    b = [edge(VP, e) for e in VAL] + [par(VP, e, GREEN) for e in ('ГД', 'ЕЖ')]
    b += [wlab(VP, e, w, GREEN if e in ('ГД', 'ЕЖ') else INK) for e, w in VAL.items()]
    b += [solid(p, v, GOLD) if v in 'ГДЕЖ' else node(p, v) for v, p in VP.items()]
    return fig(svg(456, 262, ''.join(b), maxw=460), 'Жёлтые сёла — с нечётной степенью. Зелёным показан самый дешёвый повтор.')


def v_obezd():
    need('Длины участков в километрах — К–Л 3, Л–М 2, М–Н 3', 'объезд через Р длиной `5 + 5 = 10` км')
    E = roads('К–Л 3, Л–М 2, М–Н 3')
    E.update({'ЛР': 5, 'РМ': 5})
    P = {'К': (32, 130), 'Л': (151, 130), 'М': (269, 130), 'Н': (388, 130), 'Р': (210, 29)}
    odd = {v: GOLD for v in P if sum(v in e for e in E) % 2}
    assert set(odd) == set('КЛМН') and dists(E, 'К')['Н'] == 8
    return fig(svg(420, 170, graph(P, E, {e: (BLUE, 3) for e in ('КЛ','ЛМ','МН')}, odd), maxw=420),
               'Жёлтым отмечены четыре нечётные вершины. Объезд добавил по одному ребру у Л и М и сразу два у Р.')


# ——— глава 7 ———

def v_moroz():
    need('`5 + 11 + 5 + 11 + 13 = 45`', '**Ответ на задачу:** А–В–Б–Д–Г–А, 38 км.')
    XY = {'А': (2, 10), 'Б': (11, 1), 'В': (7, 12), 'Г': (0, 0), 'Д': (5, 1)}
    D = lambda a, c: round(math.dist(XY[a], XY[c]))
    P = {v: (24 + x * 20, 30 + (12 - y) * 14) for v, (x, y) in XY.items()}
    out = []
    for r, col, cap in (('АВДГБА', RED, 'всегда в ближайший: 45 км'), ('АВБДГА', GREEN, 'самый короткий: 38 км')):
        assert str(sum(D(r[i], r[i + 1]) for i in range(5))) in cap
        es = [r[i:i + 2] for i in range(5)]
        if r == 'АВДГБА':                       # Г–Б проходит почти через Д: ведём дугой снизу
            (x1, y1), (x2, y2) = P['Г'], P['Б']
            b = [f"<path d='M{x1},{y1} Q{(x1 + x2) / 2},{y1 + 44} {x2},{y2}' fill='none' stroke='{col}' stroke-width='3.2'/>"]
            b += [edge(P, e, col, 3.2) for e in es if e != 'ГБ'] + [wlab(P, e, D(*e), col, {'ВД': 0.3, 'БА': 0.3}.get(e, 0.5)) for e in es if e != 'ГБ']
            b.append(rect(122, 208, 28, 22, BG, 'none', 0, 5) + t(136, 224, D('Г', 'Б'), col, 16, weight=600))
        else:
            b = [edge(P, e, col, 3.2) for e in es] + [wlab(P, e, D(*e), col) for e in es]
        b += [solid(p, v, GOLD) if v == 'А' else node(p, v, r=14) for v, p in P.items()]
        b.append(t(136, 254, cap, col, 16, weight=600))
        out.append(svg(280, 264, ''.join(b), maxw=300))
    return fig(row(*out, gap=14))


FIGS = {
    'Дорога А–В ведёт из А в В сразу': v_vvod,
    'За какое наименьшее число перелётов можно добраться': v_reisy,
    'Сам путь читаем с конца': v_volny,
    'Обратно по стрелкам проследим': v_kalk,
    'Какой длины самый короткий путь из А в Ж?': v_dolina,
    'Представь муравьёв': v_muravi,
    'Остановимся в тот миг': v_granica,
    'Ответ на задачу: А–Б–Г–Д–Ж.': v_nazad,
    'Сколько разных самых коротких путей ведёт из А в Е?': v_buhty,
    'Почему складываем. Любой': v_skolko,
    'Шесть дорог взяты, все сёла соединены': v_set,
    'Потренируемся на сети навигатора': v_dve_seti,
    'Все четыре нечётные': v_mosty,
    'С какой точки начинать?': v_figura,
    'Все 8 линий пройдены': v_kolco,
    'Какой наименьшей длины маршрут?': v_pochta,
    'Повторяем улицы А–Б и Б–В': v_povtor,
    'Путь между Г и Ж идёт через Д': v_sneg,
    'Объезд сделал Л и М нечётными': v_obezd,
    'Где ошиблась жадность?': v_moroz,
}


if __name__ == '__main__':
    # Опыты используют те же карты и веса, что в учебнике.
    for number, edges in enumerate((AIR, VAL, BUH, VAL, PE), 1):
        path = os.path.join(HERE, 'opyty', 'puti', f'{number:02}.js')
        code = open(path).read()
        if edges is AIR:
            pairs = re.findall(r"'([А-Я]{2})'", re.search(r'const flights = (.*)', code).group(1))
            assert pairs == list(AIR)
        else:
            weights = {pair: int(n) for pair, n in re.findall(r'([А-Я]{2}):(\d+)', code)}
            assert weights == edges, (path, weights)
    import importlib.util
    spec = importlib.util.spec_from_file_location('m2h', os.path.join(ROOT, 'tools', 'md2html.py'))
    m2h = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ['x']
    spec.loader.exec_module(m2h)
    sys.argv = argv
    _, _, chapters, _ = m2h.split_chapters(MD)
    blocks = [norm(v) for c in chapters for _, v in c['blocks']]
    out = {}
    for anchor, f in FIGS.items():
        hits = [b for b in blocks if anchor in b]
        assert len(hits) == 1, f'якорь «{anchor}» встречается в {len(hits)} блоках'
        out[anchor] = f()
    from opyty7 import dobavit
    dobavit(out, MD, 'puti')
    json.dump(out, open(VIS, 'w'), ensure_ascii=False, indent=2)
    print(len(FIGS), 'рисунков,', len(out) - len(FIGS), 'опытов,', sum('class="fx' in v for v in out.values()), 'анимаций →', os.path.relpath(VIS))
