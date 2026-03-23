class PreGrandParent:
    def __init__(self, name, height, width, hair, iq):
        self.name = name
        self.height = height
        self.width = width
        self.hair = hair
        self.iq = iq

    def about_theirself(self):
        print("We are survive WW1, WW2 and Cold War ")

    def about(self):
        print("We are Pre-Grandfather!")

class GrandParent(PreGrandParent):
    def __init__(self, name, height, width, hair, inteleqt):
        super().__init__(height, width, hair, inteleqt)
        self.name = name
        self.height = height
        self.width = width
        self.hair = hair
        self.inteleqt = inteleqt

    def about_theirself(self):
        print("We are survived WW2, Cold war")

    def about(self):
        print("We are Grandfather!")

class Parent(GrandParent):
    def __init__(self, name, height, width, hair, iq):
        super().__init__(height, width, hair, iq)
        self.name = name
        self.height = height
        self.width = width
        self.hair = hair
        self.iq = iq


    def about_theirself(self):
        print("We only survived Covid-19")

    def about(self):
        print("We are Parent!")

class Child(Parent):
    def __init__(self, name, height, width, hair, iq):
        super().__init__(height, width, hair, iq)
        self.name = name
        self.height = height
        self.width = width
        self.hair = hair

    def about_theirself(self):
        print("I only survive Covid-19")

KateSteve = PreGrandParent("Kate, Steve", 150_157, 40_60, "Popular Hair in 20x century", 95_111 )
Jake_Karen = PreGrandParent("Jake, Karen", 158_153, 47_54, "Popular Hair in 20x century", 120_105 )
John_Nastya = GrandParent("John, Nastya", 203_158, 70_49, "Popular Hair in 20x century", 105_109 )
David_Ann = GrandParent("David, Ann", 194_189, 71_47, "Popular Hair in 20x century", 96_100 )
Robert_Olivia = Parent("Robert, Olivia", 175_167, 89_149, "Basic hair ih 21x century", 90_97 )
Vitalik = Child("Vitalik", 130, 43, "крута зачиска B-)", "ще не проходив")
print(KateSteve)
print(Jake_Karen)
print(John_Nastya)
print(David_Ann)
print(Robert_Olivia)
print(Vitalik)