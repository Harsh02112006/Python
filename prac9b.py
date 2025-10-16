class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}\nAge: {self.age}")


class student(person):
    def __init__(self, name, age, course, roll, mark):
        super().__init__(name, age)
        self.course = course
        self.roll = roll
        self.mark = mark

    def display(self):
        super().display()
        print("--------Student Info--------")
        print(f"Course: {self.course}\nRoll No.: {self.roll}\nMark: {self.mark}")
        print("----------------------------")


class teacher(person):
    def __init__(self, name, age, subject, salary):
        super().__init__(name, age)
        self.subject = subject
        self.salary = salary

    def display(self):
        super().display()
        print("--------Teacher Info--------")
        print(f"Subject: {self.subject}\nSalary: {self.salary}")
        print("----------------------------")


# -------- Taking input for Student --------
print("Enter Student Details:")
s_name = input("Enter student name: ")
s_age = int(input("Enter student age: "))
s_course = input("Enter course: ")
s_roll = int(input("Enter roll number: "))
s_mark = float(input("Enter mark: "))

stud1 = student(s_name, s_age, s_course, s_roll, s_mark)

# -------- Taking input for Teacher --------
print("\nEnter Teacher Details:")
t_name = input("Enter teacher name: ")
t_age = int(input("Enter teacher age: "))
t_subject = input("Enter subject: ")
t_salary = float(input("Enter salary: "))

teach1 = teacher(t_name, t_age, t_subject, t_salary)

# -------- Display both --------
print("\n========== OUTPUT ==========")
stud1.display()
teach1.display()
