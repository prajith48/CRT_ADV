def first_neg_element_in_win(n,l):
    queue=[]
    r=[]
    for i in range(0,n):
        if l[i]<0:
            queue.append(l[i])
    if queue:
        r.append(queue[0])
    else:
        r.append(0)
    if queue and l[0]==queue[0]:
            queue.pop(0)
    
    for i in range(1,len(l)-n+1):
        j=i+n-1
        print(queue)
        if l[j]<0:
            queue.append(l[j])
        if queue:
            r.append(queue[0])
        else:
            r.append(0)
        if queue and l[i]==queue[0]:
            queue.pop(0)
        print(queue)
    print(r)