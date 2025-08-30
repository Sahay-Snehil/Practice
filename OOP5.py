

class Student:
    def __init__(self, name, roll_no, grade):
        self.name = name
        self.roll_no = roll_no
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}, Roll No: {self.roll_no}, Grade: {self.grade}")


class School:
    def __init__(self, school_name):
        self.school_name = school_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_students(self):
        print(f"\nStudents of {self.school_name}:")
        for student in self.students:
            student.display_info()


s1 = Student("Snehil", 1, "A")
s2 = Student("Kartikey", 2, "B")

my_school = School("DAV ")
my_school.add_student(s1)
my_school.add_student(s2)

my_school.show_students()

