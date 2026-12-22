"""T1pp-70-2: жетоны красных, синих и судьи. Прогон всех туров, оба повтора, сверка приёма и ловушек."""
def tur(r, b, take, give):
    assert r != b, 'ничья'
    big = max(r, b)
    if big < take: return None
    return (r - take, b + give) if r > b else (r + give, b - take)

def progon(r, b, j):
    """Строки (красные, синие, судья) по турам и номер тура, после которого у судьи 0."""
    rows = [(r, b, j)]
    while j > 0:
        r, b = tur(r, b, 4, 6)
        assert j + 4 >= 6, 'судья не может отдать 6'
        j -= 2; rows.append((r, b, j))
    n1 = len(rows) - 1
    while (s := tur(r, b, 7, 4)):
        r, b = s; j += 3; rows.append((r, b, j))
    return rows, n1

rows, n1 = progon(36, 14, 94)
assert n1 == 47 and rows[47] == (68, 76, 0)
assert len(rows) - 1 == 92 and rows[92] == (6, 3, 135)
assert all(min(s) >= 0 and sum(s) == 144 and s[0] != s[1] for s in rows)
print('ok: прогон 92 туров; тур 47 —', rows[47], '; тур 92 —', rows[92], '; ничьих и невыполнимых туров нет')

p1 = [x for x in range(0, 46) if all(rows[x + 2][i] == rows[x][i] + 2 for i in (0, 1))]
assert p1 == list(range(2, 46))
assert all(rows[x + 2][i] == rows[x][i] - 3 for x in range(47, 91) for i in (0, 1))
assert rows[2][:2] == (28, 26) and rows[46][:2] == (72, 70) and rows[89][:2] == (5, 13) and rows[91][:2] == (2, 10)
print('ok: повтор +2 верен ровно для x от 2 до 45, повтор −3 для всех x от 47 до 90')

# ловушки
def shag(r, b): return tur(r, b, 4, 6)
a0 = shag(36 + 2 * 23, 14 + 2 * 23)                 # круги от строки 0: 47 = 2 · 23 + 1
a_ost = rows[46][:2]                                # остаток забыт
lov_a = {'круги от строки 0': a0, 'забыт остаток 1': a_ost}
for k, v in lov_a.items():
    assert v != (68, 76); print('ok: ловушка а)', k, '⇒', v)
lov_b = {'стоп, когда у красных 2 < 7': (91,) + rows[91], 'судья забрал все жетоны': (47 + 144 // 3, 0, 0, 144)}
for k, v in lov_b.items():
    assert v != (92, 6, 3, 135); print('ok: ловушка б)', k, '⇒', v)
