"""T1pp-O-7, O-8, O-9: перебор всех начал, прямой прогон, сверка первых формул и таблиц."""
# --- O-7: кисточки, прогон по моментам
def o7(lim):
    r = []
    for b in range(lim):
        for m in range(lim):
            if b + m != 45 or b < m: continue          # из большого уходит m кисточек
            for s in range(lim):
                B, M, S = b - m, 2 * m, s              # момент 2
                if B != S + 22 or B < 5: continue
                B, S = B - 5, S + 5                    # момент 3
                if B == 2 * S: r.append((b, m, s))
    return r
r = o7(300)
assert r == [(37, 8, 7)], r
b, m, s = r[0]
assert (b + m, b - m - s, b - m - 2 * s) == (45, 22, 15) and -s - (-2 * s) == 22 - 15
# причёсанное (3) равносильно словам условия «b − m − 5 = 2(s + 5)»
assert all((b - m - 5 == 2 * (s + 5)) == (b - m - 2 * s == 15)
           for b in range(60) for m in range(60) for s in range(60))
print('O-7: единственный ответ (у окна, у доски, у двери) =', r[0],
      '; момент 2:', (b - m, 2 * m, s), '; момент 3:', (b - m - 5, 2 * m, s + 5))

# --- O-8: кусты
r = [(g, a) for g in range(500) for a in range(500) if a == 3 * g and a >= 8 and (g + 14) + (a - 8) == 70]
assert r == [(16, 48)], r
print('O-8: единственный ответ (голубика, малина) летом =', r[0], '; весной:', (16 + 14, 48 - 8))

# --- O-9: катер, прогон по одному рейсу
def progon(v):
    reis = bus = 0; hist = [v]
    while True:
        prihod = 18 if reis + 1 >= 4 and (reis + 1 - 4) % 3 == 0 else 0
        if v + prihod < 15: return reis, v + prihod, bus + (prihod > 0), hist, prihod
        v += prihod - 15; bus += prihod > 0; reis += 1; hist.append(v)
reis, ost, bus, hist, posl = progon(281)
assert hist[:10] == [281, 266, 251, 236, 239, 224, 209, 212, 197, 182]
assert all(hist[i + 3] == hist[i] - 27 for i in range(3, len(hist) - 3))
assert hist[3] - hist[0] != hist[6] - hist[3]           # рейсы 1–3 в круг не входят
assert posl == 0                                        # остановка не перед рейсом с автобусом: двусмысленности нет
assert divmod(236, 27) == (8, 20) and 18 - 45 == -27
assert 281 + 18 * bus - 15 * reis == ost
def priem(n):
    q, v = divmod(n - 45, 27); k = b = 0
    for ch in (18, 0, 0):
        if v + ch < 15: break
        v += ch - 15; k += 1; b += ch > 0
    return 3 + 3 * q + k, v, q + b
for n in range(45, 3000): assert priem(n) == progon(n)[:3], n
print('O-9: рейсов', reis, '; не попало на остров', ost, '; автобусов', bus,
      '; конец прогона', hist[-4:], '; приём = прогон для начал 45–2999')
