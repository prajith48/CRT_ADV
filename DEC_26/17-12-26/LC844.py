def backspaceCompare(s, t):
    stack1=[]
    s2=[]
    for i in s:
        if i == '#':
            if not stack1:
                continue
            else:
                stack1.pop()
        else:
            stack1.append(i)
    
    for i in t:
        if i == '#':
            if not s2:
                continue
            else:
                s2.pop()
        else:
            s2.append(i)
    
    if stack1==s2:
        print('true')
    else:
        print('false')


s='ab##'
t='###'
backspaceCompare(s,t)
