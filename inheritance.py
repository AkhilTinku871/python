class employee:
    company="ITC"
    name="akhil"
    salary=123456
    def show(self,):
        print(f"the name is {self.name} and its salary is {self.salary}")
class programmer(employee):
    company="delicious"
    language="python"
    def showlanguage(self):
        print(f"the name is {self.name} and he is good with {self.language} language")
a=employee()
b=programmer()
a.show()
b.showlanguage()
print(a.show,b.showlanguage)
        
    