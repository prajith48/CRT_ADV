def rotate(i,j,l):
    t=l[i]
    new_list=[t]+l[j:i]+l[i+1:]
    print(new_list)
    return (new_list) 

def selective_sort(l):
    for i in range(1,len(l)-1):
        for j in range(i-1,-1,-1):
            if l[i]<l[j]:
                continue
            else:
                break
        l=rotate(i,j,l)
    print(l)

l=[5,6,7,2,6]
selective_sort(l)