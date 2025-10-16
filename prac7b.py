ul = [1,2,3,4,5,6,7,8,9]
ol = [0,2,4,5]
cmp = []
def rem(ul,ol):
    for i in range(0,len(ul)):
        if (i not in ol):
            cmp.append(ul[i])
    print(cmp)
rem(ul,ol)