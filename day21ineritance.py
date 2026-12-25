class Person:
    def show_name(self):
        print("My name is Riya")


class Student(Person):
    def show_course(self):
        print("I am studying MCA")


student = Student()

student.show_name()
student.show_course()