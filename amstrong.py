n=isnt(input("Enter:"))
s=str(n)
temp=len(s)
sum=0
for i in s:
    sum+=int(i)**temp
if sum==n:
    print(n,"is a Amstrong number")
else:
    print(n,"is not Amstrong number")

#prime in range
def is_prime(m):
    is_prime = True
    if m<=1:
        is_prime = False
    else:
        for i in range(2,int(m**0.5)+1):
            if m%i==0:
                is_prime = False
                break
    if is_prime:
        print(m,"is a prime")
m=int(input())
for i in range(1,m+1):
    is_prime(i)

