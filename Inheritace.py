class dad:
    def __init__(self, eyes, aggressive):
        self.eyes = eyes
        self.aggressive = aggressive
    def display(self):
        print("You eye color is", self.eyes)
        print("You are aggressive", self.aggressive)
class son(dad):
    def __init__(self, age, name, eyes, aggressive):
        self.name = name
        self.age = age
        dad.__init__(self, eyes, aggressive)
obj = son("Paul", 7, "blue", True)
obj.display()