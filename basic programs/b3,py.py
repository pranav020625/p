n=int(input())
for i in range(1,n):
    if(i*(i+1)!=n):
        print("not pronic")
        break
    else:
        print("pronic")
    
