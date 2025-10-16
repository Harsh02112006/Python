def vowel(a):
    if a in ["a", "e", "i", "o", "u"]:
        print(f"{a} is a vowel.")
    else:
        print(f"{a} is a consonant.")
a = input("Enter an alphabet: ").lower()
vowel(a)