class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("\nName:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)


students = []

def add_student():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    marks = int(input("Enter marks: "))
    students.append(Student(name, age, marks))
    print("Student added successfully!")


def show_students():
    if not students:
        print("No students found")
    else:
        for s in students:
            s.display()
            print("-------------")


def search_student():
    name = input("Enter name to search: ")
    found = False

    for s in students:
        if s.name == name:
            s.display()
            found = True
            break

    if not found:
        print("Student not found")


# MENU
while True:
    print("\n===== STUDENT SYSTEM =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice")