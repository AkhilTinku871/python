class employee:
    company="ITC"
    name="Akhil"
    def show(self):
        print(f"the name of the employee {self.name} and the company is {self.company}")
class coder:
    language="python"
    def printlanguage(self):
        print(f"out of the language her is your langauage: {self.language}")
class programmer(employee,coder):
    company="ITC infratech"
    def showlanguage(self):
        print(f"the name is {self.name} and he us good with {self.language} language")
a=employee()
c=programmer()
c.show()
c.printlanguage()
c.showlanguage()