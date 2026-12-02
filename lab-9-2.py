# Lab 9 - Exercise 2
# Class Student with name, id and grades, and methods to add grades, calculate average and display info of the student.

class Student:
    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades

    def add_grade(self, grade):
        return self.grades.append(grade)

    def get_average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        print(f"Student Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Average Grade: {self.get_average()}")

# Example to test the Student class

student_1 = Student("Bob", "S12345", [])
student_1.add_grade(85)
student_1.add_grade(90)
student_1.add_grade(75)
student_1.add_grade(85)
student_1.display_info()
