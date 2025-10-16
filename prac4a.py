def fact(a):
    if a <= 0:
        return 1
    else:
        f = a*fact(a-1)
        return f
a = int(input("Enter a number: "))
result = fact(a)
print(f"{a}! = {result}") 