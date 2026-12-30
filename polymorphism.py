class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()

#addition
class calculators:
    def calculator(self, a, b=0, c=0):
        print(a+b+c)
        
obj=calculators()
obj.calculator(5)


#subtract
class calculators:
    def subtract(self, a, b=0, c=0):
        print(a-b-c)
        
obj=calculators()
obj.subtract(5,90)

#overridding
class parent:
    def animal(self):
        print("Dogs")
class child(parent):
    def animal(self):
        print("cats meow")
obj=child()
obj.animal()