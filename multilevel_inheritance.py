class employee:
    a=1
class programmer(employee):
    b=2
class manager(programmer):
    c=3
class owner(manager):
    d=4
g=employee()
print(g.a)
g=programmer()
print(g.a,g.b)
g=manager()
print(g.a,g.b,g.c)
g=owner()
print(g.a,g.b,g.c,g.d)