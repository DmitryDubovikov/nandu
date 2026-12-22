nums=[n for n in range(1000,10000) if n//10%10==n//1000+n//100%10]
print("N =",len(nums))
g={a:[b for b in range(10) if a+b<=9] for a in range(1,10)}
print("пары по первой цифре:",{a:len(v) for a,v in g.items()},"сумма",sum(map(len,g.values())))
print("четвёртых цифр после каждой пары:",{len([n for n in nums if n//100==10*a+b]) for a in g for b in g[a]})
print("первая цифра 1:",[(b,[n for n in nums if n//100==10+b][:1],[n for n in nums if n//100==10+b][-1:]) for b in range(10)])
print("ловушка, сумма не проверена:",sum(1 for a in range(1,10) for b in range(10) for d in range(10)))
print("ловушка, 0 на первом месте:",sum(1 for a in range(10) for b in range(10) for d in range(10) if a+b<=9))
print("ловушка, все цифры разные:",sum(1 for n in nums if len(set(str(n)))==4))
