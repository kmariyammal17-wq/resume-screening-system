from abc import ABC, abstractmethod

class Engine(ABC):

    @abstractmethod
    def start(self):
        pass

class Key(Engine):
    def start(self):
        print("Car Started")

obj = Key()
obj.start()

#ATM
from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def pin(self):
        pass
class HDFC(ATM):

    def pin(self):
        print("HDFC ATM PIN: 1234")

class SBI(ATM):

    def pin(self):
        print("SBI ATM PIN: 5678")

obj1 = HDFC()
obj2 = SBI()

obj1.pin()
obj2.pin()