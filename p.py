from email.policy import default

class Student:
    def __init__(self,grade,status='active'):
        self.status = status
        self.grade = grade

class Curse:
    def __init__(self,students):
        self.students = students

    def active_students(self):
        for student in self.students:
            if student.status == 'active':
                print(student)

math = Curse([Student(10),Student(8),Student(1,'dropped')])
math.active_students()












