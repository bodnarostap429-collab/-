class Human:
    height = 170
    satiety = 50


class Student(Human):
    d = 2


class WOrker(Human):
    satiety = 100


nick = Student()
ann = WOrker()
print(nick.satiety)
print(ann.satiety)


class Grandparent:
    def about(self):
        print("I am Grandparent!")

    def about_myself(self):
        print("I am Grandparent!")


class Parent(Grandparent):
    def about_myself(self):
        print("I am Parent!")


class Child(Parent):
    def __init__(self):
        super().about()
        super().about_myself()

nick = Child()
nick.about_myself()
nick.about()

class Computer:
    def __init__(self):
        super().__init__()
        self.memory = 128

class DIsplay:
    def __init__(self):
        super().__init__()
        self.resolution = "4k"

class SmartPhone(DIsplay, Computer):
    def print_info(self):
        print(self.resolution)
        print(self.memory)

iPhone = SmartPhone()
iPhone.print_info()

class Engine:
    def start(self):
        print("Engine is Starting!")

class ElectricVehicle:
    def charge(self):
        print("Charge the Electric Vehicle!")

class HybridVehicle(Engine, ElectricVehicle):
    def drive(self):
        print("Hybrid car is driving!")

car = HybridCar()
car.start()
car.drive()
car.charge()
car.drive()