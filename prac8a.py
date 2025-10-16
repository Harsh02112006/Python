import operator
g = {'a':1,'b':2,'c':3,}

s1 = sorted(g.items(), key=operator.itemgetter(1))
s2 = sorted(g.items(), key=operator.itemgetter(1), reverse=True)
print(s1)
print(s2)