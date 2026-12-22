'''
def no_of_subsets(L,t,r):
    if not l:
        r.append(t.copy())
        return
    x=l[0]
    l=l[1:]
    t.append(x)
    no_of_subsets(l,t,r)

    t.pop()
    no_of_subsets(l,t,r)

    return r

y=no_of_subsets([1,2,3,4],[],[],0)
print(y)
'''

def string_permutations(s,t,r):
    if not s:
        r.append(t.copy())
        return
    x=s[0]
    s=s[1:]
    t.append(x.lower())
    string_permutations(s,t,r)

    t.pop()
    t.append(x.upper())
    string_permutations(s,t,r)

    return r

x=string_permutations('aBc',[],[])
print(x)