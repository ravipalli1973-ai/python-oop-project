class Person:
    def show_person(self):
        print("This is Person class")


class Student(Person):
    def show_student(self):
        print("This is Student class")


# main program
s = Student()
s.show_person()
s.show_student()