def next_n_sum(n,l):
    r=[]
    sum=0
    for i in range(n):
        sum+=l[i]
    r.append(sum)
    for i in range(n,len(l)):
        sum=sum+l[i]-l[i-n]
        r.append(sum)
    print(r)

def max_of_every_window(n,l):
    r=[]
    sum=0
    max=0
    for i in range(n):
        sum+=l[i]
    max=sum
    for i in range(n,len(l)):
        sum=sum+l[i]-l[i-n]
        if sum>max:
            max=sum
    print(max)

def min_of_every_window(n,l):
    r=[]
    sum=0
    min=0
    for i in range(n):
        sum+=l[i]
    min=sum
    for i in range(n,len(l)):
        sum=sum+l[i]-l[i-n]
        if sum<min:
            min=sum
    print(min)

def max_product_of_every_window(n,l):
    r=[]
    p=1
    max=0
    for i in range(n):
        p*=l[i]
    max=p
    for i in range(n,len(l)):
        p=(p*l[i])/l[i-n]
        if p>max:
            max=p
    print(max)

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
    