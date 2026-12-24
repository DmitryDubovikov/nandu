sols = []
for b in range(0, 51):
    for f in range(0, 51):
        for t in range(0, 51):
            if b + f + t == 50 and b + f == 44 and b + t == 3 * (f + t):
                sols.append((b, f, t))
print("решений:", len(sols))
for b, f, t in sols:
    print("с птицами", b, "с цветами", f, "с поездами", t)
assert sols == [(36, 8, 6)]
