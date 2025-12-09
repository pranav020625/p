n=int(input())
c=0
temp=n
n1=temp
s=0
while(n!=0):
    c+=1
    n=n//10
while(temp!=0):
    r=temp%10
    temp=temp//10
    k=1
    for i in range(1,c+1):
        k=k*r
    s+=k
if(s==n1):
    print("amstrong")
