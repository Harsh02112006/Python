#for reversing a string
n = input("Enter something: ")
r = n[::-1]
print("Reversed:", r)


#for reversing a two digit number
m = int(input("Enter something else: "))
s = 0
while m>0:
    a = m%10
    s = s*10 + a
    m = m//10
print("Reversed:", s)