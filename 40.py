num=int(input())
sum=0
while(num>0):
    rem=num%10
    sum+=rem
    num=num//10
k=sum
if(len(str(k))<2):
    print(k)

    
    
