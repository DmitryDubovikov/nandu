"""Глава 7: кирпичи на трёх поддонах (у дома h, у ворот g, у дерева t)."""
def run(h, g, t):
    """Моменты 1, 2, 3; None — действие невыполнимо."""
    if g < h or t < 10: return None
    return [(h, g, t), (h + h, g - h, t), (h + h, g - h + 10, t - 10)]
def ok(m):
    (h1, g1, t1), (h2, g2, _), (h3, g3, t3) = m
    return g1 + t1 == h1 + 95 and h2 == g2 + 20 and h3 + t3 == g3 + 35
R = range(0, 301)
def find(cond):
    return [(h, g, t) for h in R for t in R for g in [h + 95 - t] if g >= 0 and cond(h, g, t)]
sol = find(lambda h, g, t: run(h, g, t) is not None and ok(run(h, g, t)))
assert sol == [(40, 100, 35)], sol
assert run(40, 100, 35) == [(40, 100, 35), (80, 60, 35), (80, 70, 25)]
# ловушки: у ворот в момент 2 оставлено g; 10 кирпичей не прибавлены к воротам; 10 кирпичей не вычтены у дерева; ответ числами момента 3
tr = {
    'у ворот осталось g': find(lambda h, g, t: 2 * h == g + 20 and 2 * h + t - 10 == g + 10 + 35),
    '10 не прибавлены к воротам': find(lambda h, g, t: 2 * h == g - h + 20 and 2 * h + t - 10 == g - h + 35),
    '10 не вычтены у дерева': find(lambda h, g, t: 2 * h == g - h + 20 and 2 * h + t == g - h + 10 + 35),
    'числа момента 3 вместо момента 1': [(80, 70, 25)],
}
for k, v in tr.items():
    assert (40, 100, 35) not in v
    print('ловушка:', k, '->', v)
print('ok: у дома 40, у ворот 100, у дерева 35; единственное решение при h, t от 0 до 300; моменты', run(40, 100, 35))
