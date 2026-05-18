class Vehicle:
    def start_engine(self):
        return "Engine started"
class Car(Vehicle):
    def open_trunk(self):
        return "Trunk opened"
class Bike(Vehicle):
    def kick_start(self):
        return "Bike kick-started"

c = Car()
b = Bike()

print(c.start_engine())
print(c.open_trunk())   
print(b.start_engine()) 
print(b.kick_start())    