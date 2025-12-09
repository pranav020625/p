n=int(input())
l=[int(input()) for i in range(n)]
m=int(input())
l1,l2,a=[],[],0
for i in range(n):
    if(l[i]%2==0):
        l1.append(l[i])
    else:
        l2.append(l[i])
if(m%2!=0):
    for i in range(len(l1)):
        if(l1[i]%m==0):
            a+=1
if(a>0):
    print(a)
else:
    print("average")
