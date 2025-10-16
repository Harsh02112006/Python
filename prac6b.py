l = [1,2,3,5,3,2,1]
ol = []
for i in range(len(l)):
    if l[i] < 5 and l[i] not in ol:
        ol.append(l[i])
print(ol)