from abc import abstractmethod


class Animal:
    @abstractmethod
    def make_sound(self):
        pass

    def eat(self):
        print("Animal eats food")

class Dog(Animal):

    def eat(self):
        print("Dog eats food")

    def __init__(self,name,age):
        self.__private_attributes = 10
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def get_private_attributes(self):
        return self.__private_attributes


    def set_name(self,name):
        self.__name = name
    #
    def make_sound(self):
        print("Dog makes sound")

    def show_Info(self):
        print(f"Dog: {self.__name}, age: {self.__age} ")


class Puppy(Dog):

    def __init__(self, name, age,breed):
        super().__init__(name,age)
        self.breed = breed

    def make_sound(self):
        print("Puppy makes sound")

    def show_breed(self):
        print(f"Puppy: {self.breed}")


if __name__ == "__main__":
    dog1=Dog("Buddy",5)
    dog1.make_sound()
    dog1.show_Info()

    dog1.set_name("Rocky")
    print("Updated name : ",dog1.get_name())


    puppy1=Puppy("Puppy",5,"Rocky")
    puppy1.make_sound()
    puppy1.show_Info()
    puppy1.show_breed()

    puppy1.eat()

    print(puppy1.get_private_attributes())

