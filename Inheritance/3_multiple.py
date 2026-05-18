class A:
    def show(self):
        return "From A"


class B:
    def show(self):
        return "From B"


class C(B, A):
    pass


c = C()
print(c.show())
