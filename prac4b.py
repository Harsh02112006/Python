#armstrong
n = int(input("Enter a number: "))

r = 0
s = len(str(n))
t = n
while n > 0:
    a = n % 10
    r = r + a**s
    n = n // 10
if r == t:
    print(f"{t} is an Armstrong number.")
else:
    print(f"{t} is not an Armstrong number.")

#palindrome
p = str(t)
q = p[::-1]

if p == q:
    print("number is palindrome")
else:
    print("number is not palindrome")