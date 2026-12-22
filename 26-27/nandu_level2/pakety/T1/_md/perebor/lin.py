"""Проверка линейной системы: единственность решения и нет лишних данных (ранг по дробям)."""
from fractions import Fraction as F
def rank(rows):
    m = [list(map(F, r)) for r in rows]; r = 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]; m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r: m[i] = [a - m[i][c] * b for a, b in zip(m[i], m[r])]
        r += 1
    return r, m[:r]
def check(name, eqs, answer):
    """eqs: [(коэффициенты, правая часть)] — по одному на данное, записаны с условия независимо от решения."""
    n = len(answer)
    r, _ = rank([e[0] for e in eqs]); ra, red = rank([list(e[0]) + [e[1]] for e in eqs])
    assert r == ra == n, f'{name}: решение не единственное или его нет (ранг {r}, {ra}, неизвестных {n})'
    sol = [row[-1] for row in red]
    assert sol == list(map(F, answer)), f'{name}: {list(map(str, sol))} ≠ {answer}'
    lishnie = [i + 1 for i in range(len(eqs)) if rank([e[0] for j, e in enumerate(eqs) if j != i])[0] == n]
    assert not lishnie, f'{name}: лишние данные {lishnie}'
    print(f'{name}: ok, единственное решение {[str(x) for x in sol]}, лишних данных нет')
