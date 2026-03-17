class Man:
    def __init__(self, name='man'):
        self.name = name
        print("Nick: good afternoon, here a house for family with a garden&")

class Woman:
    def __init__(self, name='Woman'):
        self.name = name
        print('Kate: how much it is?')

class Marry:
    def __init__(self, brand):
        self.brand = brand
        self.Marry =[]

    def add_WomanandMan(self, *args):
        for passenger in args:
            self.Marry.append(passenger)

    def add_child(self, *args):
        for child in args:
            self.Marry.append(child)


class Kid:
    def __init__(self, name='Dima' ):
        self.name = name
        self.Kid = []
        self.Marry = []

class Animal:
    def __init__(self, height=55, name='Dog', realname='dubl', ):
        self.height = height
        self.name = name
        self.realname = 'dubl'

class seller:
   def __init__(self, name='olka'):
       self.name = name


class House:

    def __init__(self, room1, room2, room3, room4, room5, room6, room7, price=1000 ):
        self.room1 = room1
        self.room2 = room2
        self.room3 = room3
        self.room4 = room4
        self.room5 = room5
        self.room6 = room6
        self.room7 = room7
        self.home = []
        self.price = price

nick = Man("Nick")
Kate = Woman("Kate")
WomanAndMan = Marry("Kate & Nick")
child = Marry("Kid")
dubl = Animal('dubl')
Dima = Kid("Dima")
olka = seller("olka")
Home = seller("House")
house = House("bathroom", "bedroom", "livingroom", "Dining room", "garage", "bedroom2", "wardroberoom" )
WomanAndMan.add_WomanandMan(Kate, nick)
child.add_child(Dima, Dima)
print(WomanAndMan.Marry)
print("seller: Yes, it's 1000$")
print('Nick: Ok thanks, where\'s a pet shop? ')
print("Woman: We're need to dog be friendly help our kid")
print('seller: Springfield #144 south')
print("Kid: ...mama.")

