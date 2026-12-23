"""Глава 1 учебника Т4′, дорожка из плит: узор строится целиком плита за плитой, без деления и формул решения."""
NACHALO = 'СБСКБСБСКБ'                        # десять плит рисунка

# число плит, через которое рисунок повторяется: только 5
sdvigi = [p for p in range(1, 10) if all(NACHALO[i] == NACHALO[i + p] for i in range(10 - p))]
assert sdvigi == [5], sdvigi

d = [None] + list(NACHALO)                    # d[k] — цвет плиты k
while len(d) <= 3000:
    d.append(d[-5])                           # узор продолжается так же
assert d[1:11] == list(NACHALO)

assert d[78] == 'С' == d[3] and 78 == 5 * 15 + 3
assert d[11] == 'С' == d[1] and 11 == 5 * 2 + 1
assert d[2030] == 'Б' == d[5] and 2030 == 5 * 406 and 2030 - 5 * 405 == 5
kr = [k for k in range(1, 3001) if d[k] == 'К']
assert kr[:4] == [4, 9, 14, 19]
assert kr[39] == 199 == 5 * 39 + 4
assert d[1:6].count('К') == 1
assert all(b - a == 5 for a, b in zip(kr, kr[1:]))

# чтение «повторяется весь рисунок из десяти плит» даёт ту же дорожку
assert all(d[k] == NACHALO[(k - 1) % 10] for k in range(1, 3001))

# ловушки
assert (d[2], d[1]) == ('Б', 'С')             # период 2: 78 чётное ⇒ «белая»; остаток 0 и плита 1 ⇒ «серая»
assert d[200] == 'Б'
print('OK: плита 78', d[78], '· плита 2030', d[2030], '· сороковая красная', kr[39])
