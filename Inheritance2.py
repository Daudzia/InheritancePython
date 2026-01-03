class Boss:
    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)
class Employee(Boss):
    def __init__(self, name, idnumber, salary, post):
        self.salary = salary
        self.post = post
        Boss.__init__(self, name, idnumber)

q = Employee("Daud", 200, 20000, "Intern")
q.display()