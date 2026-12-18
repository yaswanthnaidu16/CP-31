for _ in range(int(input())):
    s=input()
    a=s.count('0')
    b=s.count('1')
    ans=0
  
    for i in s:
        if i=='0' and b>0:
            b-=1
        elif i=='1' and a>0:
            a-=1
        else:
            ans+=1
            break
          
    print(ans)
