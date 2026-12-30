class Bank:
    def __init__(self):
        self.__balance = 5000

    def display(self):
        print("Balance:", self.__balance)

b = Bank()
b.display()

class Bank:
    def __init__(self):
        self.__name="Mari"
        self.age=21
    def display(self):
        print(self.__name)
        print(self.age)

A1=Bank()
A1.display()
A1.name="Manju"

class SubBank(Bank):
    def show(self):
        print(self.__name)
        print(self.age)

A=SubBank()
A.show()