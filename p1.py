def greatest(a,b,c):
    if(a>b and a>c):
        return a
    if(b>a and b>c):
        return b
    if(c>a and c>b):
        return c
a=12
b=13
c=1
print(greatest(a,b,c))        