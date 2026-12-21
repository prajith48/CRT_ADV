def max_substr(l,k):
    t={}
    i,mx=0,0
    for j, val in enumerate(l):
        t[val]=t.get(val,0)+1
        while(len(t)>k):
            if t[l[i]]>0:
                t[l[i]]-=1
                if t[l[i]]==0:
                    t.pop(l[i])
            i+=1
        if(len(t)==k):
            mx=max(mx,j-i+1)
    print(mx)

l='abaccdeeefeeda'
max_substr(l,3)