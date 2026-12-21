#USING LAST ELEMENT
def sort_insert(l,k):
    if l[-1]<k or (not l):
        l.append(k)
        return
    if l[-1]>k:
        x=l.pop(-1)
        sort_insert(l,k)
        l.append(x)
        return l

#USING INDEX
def sort_insert_index(l,k,i):
    if l[i]<k or (not l):
        l.append(k)
        return
    if l[i]>k:
        x=l.pop(i)
        sort_insert_index(l,k,i-1)
        l.append(x)
        return l



l=[2,5,7,9]
y=sort_insert(l,4)
x=sort_insert_index(l,4,len(l)-1)
print(y)
print(x)