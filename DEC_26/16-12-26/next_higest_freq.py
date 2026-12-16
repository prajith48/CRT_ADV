def next_greatest(inp):
    l=set(inp)
    freq={}
    for i in l:
        freq[i]=0
    for j in inp:
        freq[j]=freq[j]+1

    stack=[]
    result=[]
    for i in range(len(inp)-1,-1,-1):
        if not stack:
            result.append(-1)
            stack.append(inp[i])
        else:
            while stack and freq[inp[i]]>=freq[stack[-1]]:
                stack.pop()
            if not stack:
                result.append(-1)
                stack.append(inp[i])
            else:
                result.append(stack[-1])
                stack.append(inp[i])
    print(f"input: {inp}")            
    print(f"result: {result[::-1]}")
    print(freq)

l=[1,2,1,3,4,3,3,4,2,1,2]
next_greatest(l)

