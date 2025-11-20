class employee:
    def __init__(self):
        print("employee")
    a=1
class programmer(employee):
    def __init__(self):
        print("programmer")
    b=2
class manager(programmer):
    def __init__(self):
        super().__init__()
        print("manager")
    c=3
g=employee()
print(g.a)
f=programmer()
print(f.a,f.b)
o=manager()
print(o.a,o.b,o.c)
