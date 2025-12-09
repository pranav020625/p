n=int(input())
l=[]
s=0
for i in range(n):
    l.append(int(input()))
l.sort()
print(l)
k=int(input())
for i in range(k):
    s=s+l[i]
e=int(input())
if(s<e):
    print("average")
else:
    print("outstanding")
    
