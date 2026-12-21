def max_no_of_gifts(l,k):
    gifts={}
    i,mx=0,0
    for j, val in enumerate(l):
        gifts[val]=gifts.get(val,0)+1
        while (len(gifts)>k):
            gifts[l[i]]-=1
            if gifts[l[i]]==0:
                gifts.pop(l[i])
            i+=1
        if(len(gifts)==k):
            mx=max(mx,j-i+1)
    print(mx)

