"""Глава 2, гитара и флейта: полный перебор трёх групп.

«Ни одного» условие не определяет, и на ответы эта группа не влияет: проверено для каждого её значения от 0 до 20.
"""
M = 60
sol = [(g, b, f) for g in range(M + 1) for b in range(M + 1) for f in range(M + 1)
       if g + b == 41 and b == 13 and f == 21]
assert len(sol) == 1
g, b, f = sol[0]
assert min(g, b, f) > 0
otvety = set()
for n in range(21):
    lyudi = [(1, 0)] * g + [(1, 1)] * b + [(0, 1)] * f + [(0, 0)] * n
    assert sum(x for x, _ in lyudi) == 41
    otvety.add((sum(x and not y for x, y in lyudi), sum(y for _, y in lyudi), sum(bool(x or y) for x, y in lyudi)))
assert otvety == {(28, 34, 62)}
assert 41 + 34 == 75 and 75 - 13 == 62 and 34 - 13 == 21
print('ok', 'только гитара', g, 'оба', b, 'только флейта', f, 'флейта', b + f, 'хотя бы один', g + b + f)
