from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional, List



@dataclass
class Student:
    name: str
    enrollments: List[Enrollment] = field(default_factory=list)

    def enroll(self, course: "Course"):
        enrollment = Enrollment(self, course)
        self.enrollments.append(enrollment)
        course.enrollments.append(enrollment)

@dataclass
class Course:
    title: str
    enrollments: List[Enrollment] = field(default_factory=list)

    def students(self) -> List["Student"]:
        return [e.student for e in self.enrollments]

    def active_students(self) -> List["Student"]:
        students = []
        for enrolment in self.enrollments:
            if enrolment.status == 'active':
                students.append(enrolment.student)
        return students




@dataclass
class Enrollment:
    student: Student
    course: Course
    grade: Optional[int] = None
    status: str = "active"

    def set_grade(self, grade: int) -> None:
        if not 0 <= grade <= 12:
            raise ValueError("Grade must be between 0 and 12")
        self.grade = grade

    def drop(self) -> None :
        self.status = "dropped"






