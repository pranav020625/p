n1=int(input())
n2=int(input())
l1=[]
l2=[]
for i in range(1,n1+1):
    if(n1%i==0):
        l1.append(i)
print(l1)
for i in range(1,n2+1):
    if(n2%i==0):
        l2.append(i)
print(l2)
for i in l1:
    for j in l2:
        if(l1[i]==l2[j]):
            print(i)

        
        
