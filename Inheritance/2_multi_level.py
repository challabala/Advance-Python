class Person:
    def __init__(self, name):
        self.name = name

    def who_am_i(self):
        return f"I am {self.name}"

class Employee(Person):
    def __init__(self, name, emp_id):
        super().__init__(name)
        self.emp_id = emp_id

    def get_emp_id(self):
        return self.emp_id

class Manager(Employee):
    def __init__(self, name, emp_id, team_size):
        super().__init__(name, emp_id)
        self.team_size = team_size

    def get_team_info(self):
        return f"Manager of {self.team_size} people"

m = Manager("Rahul", 101, 5)
print(m.who_am_i()) 
print(m.get_emp_id())
print(m.get_team_info())




class Flyer:
    def fly(self):
        return "I can fly"

class Swimmer:
    def swim(self):
        return "I can swim"

class Duck(Flyer, Swimmer):
    pass

d = Duck()
print(d.fly())   
print(d.swim())