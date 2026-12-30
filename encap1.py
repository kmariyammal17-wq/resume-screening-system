#Task1:
class Company:
    def __init__(self):
        self.__empname="Mari"
        self.age=21
    def display(self):
        print(self.__empname)
        print(self.age)
    def setter(self, empname):
        self.__empname=empname
    def getter(self):
        print(self.__empname)

A1=Company()
A1.display()
A1.setter("Manju")
A1.getter()
A1.display()
    