class A:
    def greet(self) -> None:
        print("A.greet")


class B(A):
    def greet(self) -> None:
        print("B.greet (before)")
        super().greet()
        print("B.greet (after)")


class C(A):
    def greet(self) -> None:
        print("C.greet (before)")
        super().greet()
        print("C.greet (after)")


class D(B, C):
    def greet(self) -> None:
        print("D.greet (before)")
        super().greet()
        print("D.greet (after)")


if __name__ == "__main__":
    print("MRO:", [cls.__name__ for cls in D.mro()])
    D().greet()

