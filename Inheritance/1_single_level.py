# Parent / Base / Super class
# Child / Derived / Sub class
"""
class Parent:
    def common_method(self):
        print("I am in Parent")

class Child(Parent):
    def child_method(self):
        print("I am in Child")

c = Child()     
c.common_method()
c.child_method() 
"""


class Parent:
    def greet(self):
        print("Hello from Parent")

class Child(Parent):
    def greet(self):
        super().greet()      # call Parent.greet
        print("Hello from Child")

a = Child()
a.greet()
