#singe :
class Parent:
    def display(self):
        print("This is Parent class")

class Child(Parent):
    def show(self):
        print("This is Child class")

c = Child()
c.display()
c.show()

#hybrid :
class Parent1:
    def display(self):
        print("Class A")

class Parent2(Parent1):
    def show(self):
        print("Class B")

class Child(Parent1):
    def print_data(self):
        print("Class C")

class D(Parent2, Child):
    def result(self):
        print("Class D")

obj= D()
obj.display()
obj.show()
obj.print_data()
obj.result()