def prefix_sum(l,i,j):
    sum=[]
    for k in range(len(l)):
        if not sum:
            sum.append(l[k])
        else:
            sum.append(sum[k-1]+l[k])
    if i>0:
        print(sum[j]-sum[i-1])
    else:
        print(sum[j])

l=[1,2,3,4]
prefix_sum(l,0,2)