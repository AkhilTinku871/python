n=5
for i in range(1,n+1):
    for k in range(n-i):
        print('',end=' ')
    for j in range(i):
        print('*',end=' ')
    print()
m=5
for s in range(1,m+1):
    for r in range(s):    
        print('',end=' ')
    for n in range(m-s):
        print('*',end=' ')
    print()