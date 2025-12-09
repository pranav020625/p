s=input()
s=list(s)
st=[]
for i in s:
    if i not in st:
        st.append(i)
print(st)
for i in st:
    k=str(s.count(i))
    print(i+k,end="")
    
    
