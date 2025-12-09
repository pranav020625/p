n=int(input())
f=0
for i in range(n):
    if(i*(i+1)==n):
       f=1
       break
if(f==1):
    print("pronic number")
else:
    print("not pronic")

