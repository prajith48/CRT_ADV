def water_stored(l):
    def left_max(l):
        lm=[]
        stack=[]
        for i in l:
            if not stack:
                stack.append(i)
                lm.append(i)
            else:
                if i>=stack[-1]:
                    stack.append(i)
                lm.append(stack[-1])
        return (lm)

    def right_max(l):
        rm=[]
        stack=[]
        for i in range(len(l)-1,-1,-1):
            if not stack:
                stack.append(l[i])
                rm.append(l[i])
            else:
                if l[i]>=stack[-1]:
                    stack.append(l[i])
                rm.append(stack[-1])
        return (rm[::-1])

    lm=left_max(l)
    rm=right_max(l)
    t=[]
    r=0
    for i in range(len(l)):
        t.append(min(lm[i],rm[i]))
    
    for i in range(len(l)):
        r+=(abs(t[i]-l[i]))
    
    return r

def water_stored_optimal(l):
    def left_max(l):
        lm=[]
        stack=[]
        for i in l:
            if not stack:
                stack.append(i)
                lm.append(i)
            else:
                if i>=stack[-1]:
                    stack.append(i)
                lm.append(stack[-1])
        return (lm)

    lm=left_max(l)
    rm=left_max(l[::-1])[::-1]
    r=0
    for i in range(len(l)):
        r+=(min(lm[i],rm[i])-l[i])
    
    return r



l=[4,1,2,4,3,6,5,7,6]
water_stored(l)
