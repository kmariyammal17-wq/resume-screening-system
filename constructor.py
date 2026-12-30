#student:
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s1 = Student("Mari", 21)
s2 =Student("Manju", 22)
s1.display()
s2.display()

#Bank:
class Bank:
    def __init__(self, accno, contactno):
        self.accno=accno
        self.contactno=contactno

    def display(self):
        print("accno", self.accno)
        print("contactno",self.contactno)

b1 =Bank(98765090,9876543210)
b2 =Bank(89765064,8765490317)
b1.display()
b2.display()

