#we start from n and copy every next no to 1 previous place, here i=n initially
def del_nth_element(l,n,i):
    if i>=n and i<len(l)-1:
        l[i]=l[i+1]
        i+=1
        return del_nth_element(l,n,i)
    else:
        return l
    
x=del_nth_element([10,20,30,40,50],0,0)
print(x)