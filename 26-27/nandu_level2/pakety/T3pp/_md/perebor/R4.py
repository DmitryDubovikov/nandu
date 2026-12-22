D=[2,3,5,6,8,9]
g={a:[10*a+b for b in D if (10*a+b)%3==0] for a in D}
print(g, sum(map(len,g.values())))
