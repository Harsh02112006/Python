#seperator
for i in range(1,21):
    print(i,i**2,sep='---')



# *
# **
# ***
# ****
# this pattern

rows = int(input("Enter number of rows: "))
for i in range(rows):
    for j in range(i+1):
        print("*",end="")
    print()



# similiar pattern in reverse

rows = int(input("Enter number of rows: "))
for i in range(rows,0,-1):
    for j in range(i):
        print("*",end="")
    print()




#diamond pattern

rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))
for i in range(rows - 1, 0, -1):
    print(" " * (rows - i) + "*" * (2 * i - 1))



#rectangle using python

def rectangle(width, height):
    for i in range(height):
        print('*' * width)
height = int(input("Enter height: "))
width = int(input("Enter width: "))
rectangle(width, height)




#sum of digits of a number
def sumod(n):
    sum = 0
    while n > 0:
        digit = n % 10
        sum += digit
        n //= 10
    return sum
n = int(input("Enter a number: "))
print(f"Sum of digits of {n} is {sumod(n)}")




#sabse pehle jaha different character milega 2 string mein uska index return karna hai
def first_diff(str1, str2):
    min_len = min(len(str1), len(str2))
    for i in range (min_len):
        if str1[i]!=str2[i]:
            return i
        if len(str1)!=len(str2):
            return min_len
    return -1
print("apple and apply :",first_diff("apple","apply"))
print("hello and hell :",first_diff("hello","hell"))


#