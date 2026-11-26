class Student:

    def show_marks(self):
        print(self.marks)


s1 = Student()
s2 = Student()

s1.marks = 90
s2.marks = 75

s1.show_marks()
s2.show_marks()