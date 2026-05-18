# access modifiers
# public private protected

class Myclass:

    # class variables
    var1 = "challa"
    var2 = "balaji"

    # instance variables
    def __init__(self, dny1, dny2, dny3):  # automatically triggered when object is created
        self.dny1 = dny1  # public variable
        self.__dny2 = dny2  # private variable
        self._dny3 = dny3  # protected variable

    def fun1(self):
        print(f"hello world, {self.dny1}")

    def fun2(self):
        print(f"hello world, {self.__dny2}")

    def fun3(self):
        print(f"hello world, {self.dny3}")


# create an object
obj = Myclass("abc", "def", "xyz")
obj.fun1()
obj.dny2 = "balaji"
print(obj.dny2)
obj.fun2()
print(obj.dny1)
# print(obj.__dny2) # raise an error 
print(obj._dny3)


# Myclass.fun1(obj)
# print(obj.var1)
# obj.var1 = "Balaji"
# print(obj.var1)
