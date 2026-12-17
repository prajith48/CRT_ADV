def bubble_Sortt(l):
    x=len(l)-1
    while True:
        n=x-1
        for i in range(n):
            flag=0
            if l[i]>l[i+1]:
                l[i],l[i+1]=l[i+1],l[i]
                flag+=1
        if flag==0:
            break
        n-=1
    print(l) 


def bubble_Sort(l):
    for k in range(0,len(l)):
        for i in range(0,len(l)-1-k):
            flag=0
            if (l[i]>l[i+1]):
                l[i],l[i+1]=l[i+1],l[i]
                flag+=1
        if flag==0:
            break
    print(l)


l=[2,3,1]
bubble_Sort(l)
