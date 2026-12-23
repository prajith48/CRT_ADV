
def backspaceCompare(s, t):
    s1=[]
    s2=[]
    for i in s:
        if i == '#':
            if not s1:
                continue
            else:
                s1.pop()
        else:
            s1.append(i)
    
    for i in t:
        if i == '#':
            if not s2:
                continue
            else:
                s2.pop()
        else:
            s2.append(i)
    
    if s1==s2:
        return True
    else:
        return False
    

        
                
        