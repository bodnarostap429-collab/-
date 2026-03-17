class Student:
    amount_of_Students = 0
    print("Hi!")
    def __init__ (self, height=15000, name=None):
        self.name = name
        self.height = height
        Student.amount_of_Students += 1
    def __bool__ (self):
        return self.name != None
    def grow (self, height=2):
        self.height+=height

    def __del__ (self):
        print()

    def showStudentInfo(self):
        print(f"Hi i am {self.name}. height = {self.height}")

unknow = Student(name = 'unknow')
print(unknow.__bool__())
Chronos = Student(name='Cesus')

Bob = Student(height=150, name='Bob')
print(Chronos.height)
print(Bob.height)
print(Bob.name)

Chronos.grow(height=6)
print(Chronos.height)


print(Student.amount_of_Students)

Chronos.showStudentInfo()
Bob.showStudentInfo()