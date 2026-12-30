class Bank:
    def __init__(self):
        self.__name="Mari"
        self.age=21
    def display(self):
        print(self.__name)
        print(self.age)
    def setter(self, name):
        self.__name=name
    def getter(self):
        print(self.__name)
A1=Bank()
A1.display()
A1.setter("Manju")
A1.getter()
A1.display()
