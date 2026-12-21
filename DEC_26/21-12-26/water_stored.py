def water_stored(l):
    r=[]
    for i, val in enumerate(l):
        if i==0:
            r.append(0)
        elif i==len(l)-1:
            r.append(0) 
        else:
            if val<l[i-1] and val<l[i+1]:
                r.append(min(l[i-1],l[i+1])-val) 
            else:
                r.append(0) 
    print(r)

l=[4,2,1,4,3]
water_stored(l)