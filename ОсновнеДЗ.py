class Physic:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start

class Algebra:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start
        
class Geomtery:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start
        
class Biology:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start
        
class Geography:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start
        
class English:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start
        
class Art:
    def __init__(self, what_about, when_start):
        self.what_about = what_about
        self.when_start = when_start
        
class Subjects:
    def __init__(self, what_about, when_start):
        super().__init__(Art, Algebra, English, Geomtery, Geography, Biology,)

Physic = Physic("Teach rule of physics", "in 7 class")
Algebra = Algebra("teach +, -, /, *, etc.", "in 7 class")
Geography = Geography("teach continets and earth", "in 6 class")
Geomtery = Geomtery("teach geometry figure", "in 7 class")
Biology = Biology("teach animals, plants and human", "in 7 class")
English = English("teach Correctly speaking", "in 1 class")
Art = Art("so good drawing", "in 1 class")
Subjects = Subjects(Art, Algebra, English, Geomtery, Geography, Biology,)
print(Subjects)