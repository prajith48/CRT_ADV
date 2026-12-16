def next_smallest_optimal(inp):
    stack=[]
    result=[]
    for i in range(len(inp)-1,-1,-1):
        if not stack:
            result.append(-1)
            stack.append(inp[i])
        else:
            while stack and inp[i]<=stack[-1]:
                stack.pop()
            if not stack:
                result.append(-1)
                stack.append(inp[i])
            else:
                result.append(stack[-1])
                stack.append(inp[i])
    print(l)            
    print(result[::-1])

