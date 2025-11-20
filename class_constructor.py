class employee:
    language="python"
    salary=2400000
    def __init__(self,language,salary):#dunder method which is automatically called
        self.language=language
        self.salary=salary
        print("i am creating an object")
    def info(self):
        print(f"salary of an employee is{self.salary}")
akhil=employee("Java",2400000)
print(akhil.language,akhil.salary)
