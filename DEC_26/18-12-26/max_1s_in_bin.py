def max_1s_in_bin(k,l):
    mx,i,j,s=0,0,0,0
    zero_count=k
    while(j<len(l)):
        if l[j]==1:
            s+=1
            j+=1
        else:
            if zero_count!=0:
                s+=1
                j+=1
                zero_count-=1
            else:
                if l[i]==0:
                    zero_count+=1
                    s-=1
                else:
                    s-=1
                i+=1
        mx=max(s,mx)
    print(mx)



l=[1,0,1,1,0,1,0,1,0,1,0,1,1,1,0,0,0,0,1,1,1,0,1,0,1,1,0,1,0,1,0]
max_1s_in_bin(2,l)