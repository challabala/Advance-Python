class Myclass:

    # class variables
    var1 = "challa"
    var2 = "balaji"

    # instance variables
    def __init__(self, dny1, dny2, dny3):  # automatically triggered when object is created
        self.dny1 = dny1
        self.dny2 = dny2
        self.dny3 = dny3

    def fun1(self):
        print(f"hello world, {self.dny1}")

    def fun2(self):
        print(f"hello world, {self.dny2}")

    def fun3(self):
        print(f"hello world, {self.dny3}")


# create an object
obj = Myclass("abc", "def", "xyz")
obj.fun1()
Myclass.fun1(obj)

print(obj.var1)
obj.var1 = "Balaji"
print(obj.var1)
