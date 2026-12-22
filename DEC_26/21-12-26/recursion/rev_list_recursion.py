def rev_list_recursion(l,i):
    if i<0:
        return l
    else:
        x=l[i]
        rev_list_recursion(l,i-1)
        l[len(l)-i-1]=x
        return l

def rev_list(l,i,j):
    if i>=j:
        return 
    l[i],l[j]=l[j],l[i]
    i+=1
    j-=1
    rev_list(l,i,j)
    return l

x=rev_list([1,2,3,4],0,3)
print(x)