class student:
    def display(self):
        print("name")
class graduate(student):
    def year(self):
        print("year")
obj=graduate()
obj.year()
obj.display()

#multi-level :
class Grandparent:
    def display(self):
        print("Grandfather class")

class Father(Grandparent):
    def show(self):
        print("Father class")

class Child(Father):
    def print_data(self):
        print("Child class")

c = Child()
c.display()
c.show()
c.print_data()

#hierarchical :
class Parent:
    def display(self):
        print("Parent class ")
class son(Parent):
    def show(self):
        print("Child Class 1")
class Daughter(Parent):
    def print_data(self):
        print("Child class 2")

s = son()
s.display()
s.show()

#multiple :
class Father:
    def father(self):
        print("Father class")

class Mother:
    def mother(self):
        print("Mother class")

class Child(Father, Mother):
    def child(self):
        print("Child class")

c = Child()
c.father()
c.mother()
c.child()