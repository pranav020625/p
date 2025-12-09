n=input()
f=0
for i in range(1,len(n)):
    s=n[:i]
    nu=len(n)//len(s)
    if s*nu==n:
        f=1
        break
if f==1:
    print("true")
    
    
