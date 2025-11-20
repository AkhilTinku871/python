try:
    a=int(input("enter the value:"))
    b=int(input("enter the value:"))
    print(a/b)
except ZeroDivisionError as z:
    print("the value is not divisible by zero")
except ValueError as s:
    print("the give term is value")
