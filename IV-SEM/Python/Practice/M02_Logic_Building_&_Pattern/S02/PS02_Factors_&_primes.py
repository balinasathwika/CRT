'''
1)read a number from user?

n=int(input())
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
print(count)
'''
'''
2)Given a signed 32-bit integer x, return x with its digits reversed.If reversing x
causes the value to go outside the signed 32-bit integer range [-2^31, 2^31-1],then return 0.

Assume the environment does not allow you to store 64-bit integers?

n=int(input())
if n>=0:
    print(int(str(n)[::-1]))
else:
    n=-1*n
    print(-1*int(str(n)[::-1]))
'''
'''
#check whether the given number is prime or not?

n = int(input())

if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
else:
    print("Not Prime")
'''