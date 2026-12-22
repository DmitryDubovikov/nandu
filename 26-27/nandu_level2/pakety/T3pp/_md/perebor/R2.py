g={a:[10*a+b for b in range(a+1,10)] for a in range(1,10)}
print({a:len(v) for a,v in g.items()}, sum(map(len,g.values())))
