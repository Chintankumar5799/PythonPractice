class Car:
    x=10
    def __init__(self,id,name):
        print("oop")
        self.id=id
        self.name=name


    def greet(self):
        print("hello")

    def getModel(self):
        print(f"{self.id} and {self.name}")

class Engine(Car):
    # def __init__(self,id,name):
    #     Car.__init__(self,id,name)

    @classmethod
    def getType(cls,engineType):
        return f"engineType is {engineType}"

    @staticmethod
    def getAverage(liter, km):
        return f"avg is {km/liter}"



obj1=Engine(8,"BMW")
obj1.greet()
print(obj1.getModel())
print(Engine.getAverage(2,60))
print(obj1.getType("V8"))



obj2=Car(0,"default name")
obj2.getModel()
print(Car.x+1)
print(Engine.x)

print(int(35)+float(50))