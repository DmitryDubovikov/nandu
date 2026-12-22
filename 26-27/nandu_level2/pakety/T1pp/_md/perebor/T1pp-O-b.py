"""Условия на опознание T1pp-O-4, O-5, O-6: прямой прогон всех начальных раскладов и сверка записанных уравнений."""

# O-4: пирожки на красном, белом, зелёном подносе
def run4(r, w, g):
    if r < 8: return None
    return [(r, w, g), (r - 8, w + 8, g), (r - 8, w + 8, 2 * g)]
sol4, eq4, n4 = [], [], 0
for r in range(121):
    for w in range(121):
        for g in range(121):
            n4 += 1
            m = run4(r, w, g)
            if m and sum(m[1]) == 78 and sum(m[2]) == 99 and m[2][1] == m[2][0] + 15:
                sol4.append((r, w, g))
            if r + w + g == 78 and (r - 8) + (w + 8) + 2 * g == 99 and w + 8 == r - 8 + 15:
                eq4.append((r, w, g))
assert len(sol4) == 1 and sol4 == eq4, (sol4, eq4)
m = run4(*sol4[0])
print('O-4: раскладов', n4, '— подходит один', sol4[0], '; моменты', m, '; принесли', m[2][2] - m[1][2])

# O-5: n новых детей в каждый зал, h ушли домой из баскетбольного
def run5(n, h):
    if n < 1 or not 1 <= h <= 40 + n: return None
    return [(40, 11), (40 + n, 11 + n), (40 + n - h, 11 + n)]
sol5, eq5 = [], []
for n in range(501):
    for h in range(601):
        m = run5(n, h)
        if m and m[1][0] == 2 * m[1][1] and m[2][0] == m[2][1] + 5: sol5.append((n, h))
        if 40 + n == 2 * (11 + n) and 40 + n - h == 11 + n + 5: eq5.append((n, h))
assert len(sol5) == 1 and sol5 == eq5, (sol5, eq5)
print('O-5: пар (n, h)', 501 * 601, '— подходит одна', sol5[0], '; моменты', run5(*sol5[0]))

# O-6: гвозди в красном и синем ведре
def run6(r, b):
    if r < 10 or (r - 10) % 2: return None
    k = (r - 10) // 2
    return [(r, b), (r - 10, b + 10), (k, b + 10 + k)]
sol6 = []
for r in range(91):
    for b in range(91):
        m = run6(r, b)
        if m and sum(m[0]) == 90 and m[2][1] == 5 * m[2][0]: sol6.append((r, b))
assert len(sol6) == 1, sol6
for r in range(-200, 201):          # каждая строка причёсывания равносильна (2)
    for b in range(-200, 201):
        s = [2 * (b + 10) + (r - 10) == 5 * (r - 10), 2 * b + 20 + r - 10 == 5 * r - 50,
             5 * r - 50 == 2 * b + r + 10, 4 * r - 2 * b == 60, 2 * r - b == 30]
        assert len(set(s + [(b + 10) + (r - 10) / 2 == 5 * (r - 10) / 2])) == 1
assert sum(sol6[0]) == 90 and 2 * sol6[0][0] - sol6[0][1] == 30
print('O-6: раскладов', 91 * 91, '— подходит один', sol6[0], '; моменты', run6(*sol6[0]), '; причёсывание равносильно')
