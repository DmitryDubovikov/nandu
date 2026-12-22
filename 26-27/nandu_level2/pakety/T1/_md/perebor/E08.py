sols=[(x,2*x,x+2*x+20) for x in range(1,400) if 10*x+20*2*x+50*(3*x+20)==4000]
print('E08 точилки, линейки, пеналы:', sols); assert sols==[(15,30,65)]
