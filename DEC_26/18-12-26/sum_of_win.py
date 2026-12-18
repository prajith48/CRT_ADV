def sum_of_win(k,l):
    sum=0
    count=0
    i,j=0,0
    while j<len(l):
        if sum<k:
            sum+=l[j]
            j+=1
            continue
        elif sum==k:
            count+=1
        else:
            sum-=l[i]
            i+=1
        if j==len(l)-1 and sum<k:
            break
    print(count)

def sum_of_wind(k,l):
    s=0
    count=0
    i,j=0,0
    mx=0
    while(j<len(l)):
        s+=l[j]
        while s>k:
            s-=l[i]
            i+=1
        if (s<=k):
            j+=1
            if (s==k):
                mx=max(mx,j-i)
    print(mx)


sum_of_wind(5,[1,1,1,2,0,1,4,1,1,1,1,2])



        