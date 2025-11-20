n=int(input("enter the value:"))
table=[n*i for i in range(1,11)]
with open("tables.txt","a") as f:
    f.write(f"table of {n}:{str(table)}\n")