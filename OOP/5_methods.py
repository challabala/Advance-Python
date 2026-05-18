# Instant Method

class Student:
    def __init__(self, roll_no, name, age):
        self.roll_no = roll_no
        self.name = name
        self.age = age

    def show(self):
        print(f"Roll: {self.roll_no}, Name:{self.name}, Age:{self.age}")

    def update(self, roll_no, age):
        self.roll_no = roll_no
        self.age = age


stu = Student(22, "Balaji", 14)
stu.show()
stu.update(3328, 23)
stu.show()

# Class Methods


class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_str):
        year, month, day = map(int, date_str.split('-'))
        return cls(year, month, day)


# Usage
d = Date.from_string("2026-05-07")
print(d.year)  # 2026
print(d.month)  # 5


# Static Methods

class Calculator:
    @staticmethod
    def add(x, y):
        return x + y

    @staticmethod
    def multiply(x, y):
        return x * y

    @staticmethod
    def sub(x, y):
        return x-y


# Call without instance
print(Calculator.add(5, 3))  # 8
print(Calculator.multiply(4, 6))  # 24

# Or with instance (same result)
calc = Calculator()
print(calc.add(5, 3))  # 8
print(calc.sub(5, 3))  # 2
