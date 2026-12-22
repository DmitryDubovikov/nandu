g={a:[10*a+b for b in range(10) if (a+b)%2==0] for a in range(1,10)}
print(g, sum(map(len,g.values())))
