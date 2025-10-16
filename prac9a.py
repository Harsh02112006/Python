#passing parameters

class student:
    def __init__(self,name,course,roll):
        self.name = name
        self.course = course
        self.roll = roll
    def display(self):
        print("--------Student Info--------")
        print(f"Name: {self.name}\nCourse: {self.course}\nRoll No.: {self.roll}")

s1 = student("Harsh","BCA",56)
s2 = student("Rohan","BBA",34)
s1.display()
s2.display()

#user input

class student:
    def __init__(self,name,course,roll):
        self.name = name
        self.course = course
        self.roll = roll
    def display(self):
        print("--------Student Info--------")
        print(f"Name: {self.name}\nCourse: {self.course}\nRoll No.: {self.roll}")

studentlist = []
n = int(input("Enter number of students: "))
for i in range(n):
    name = input("Enter name: ")
    course = input("Enter course: ")
    roll = int(input("Enter roll no.: "))
    studentlist.append(student(name,course,roll))
for s in studentlist:
    s.display()
