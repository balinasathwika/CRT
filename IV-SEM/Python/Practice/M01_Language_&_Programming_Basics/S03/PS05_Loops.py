'''for and while
syntax:
for variable in iterable:
'''
n=int(input("Enter a num:"))
for i in range(1,n+1):
    print(i, end=" ")
    i=1
    while i<=n:
        print(i)
        i+=1