def hist(l):
    p = len(l)
    for i in range(p):
        print("*"*l[i])
p = []
for k in range(5):
    n = int(input("Enter a number: "))
    p.append(n)
hist(p)