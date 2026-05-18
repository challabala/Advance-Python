class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no

class Employee(Person):
    def __init__(self, name, emp_id):
        super().__init__(name)
        self.emp_id = emp_id

class TeachingAssistant(Student, Employee):
    def __init__(self, name, roll_no, emp_id, course):
        Student.__init__(self, name, roll_no)
        Employee.__init__(self, name, emp_id)
        self.course = course

    def info(self):
        return f"{self.name} - {self.roll_no} - {self.emp_id} - {self.course}"

ta = TeachingAssistant("Kiran", "21CSE45", 501, "Python")
print(ta.info())  