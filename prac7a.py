def comp(ul,ol):
    for i in ul:
        if ul[i]  in ol:
            return True
    return False

ul = [1,2,3,4,5,6,7,8,9]
ol = [6,5,4,2,8,7,9,5,12]
print(comp(ul,ol))