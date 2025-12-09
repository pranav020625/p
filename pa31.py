s=input().split()
l=[]
for i in s:
    f=i[0].upper()
    k=i[-1].upper()
    l=l+[f+i[1:-1]+k]
print(*l)
