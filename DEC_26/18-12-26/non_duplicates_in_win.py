def non_duplicates_in_win(n,l):
    queue=[]
    count=0
    for i in range(0,n):
        queue.append(l[i])
    if len(queue)==len(set(queue)):
        count+=1
    for i in range(1,len(l)-n+1):
        queue.pop(0)
        queue.append(l[i+n-1])
        if len(queue)==len(set(queue)):
            count+=1
    
    print(count)

l=[5,7,7,4,2,2,1]
non_duplicates_in_win(3,l)
