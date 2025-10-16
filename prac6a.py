def pan(s):
    a  = "abcdefghijklmnopqrstuvwxyz"
    s = s.lower()
    for i in a:
        return False
    return True

s = input("Enter a sentence:")
if pan(s):
    print("The sentence is a pangram")
else:
    print("The sentence is not a pangram")