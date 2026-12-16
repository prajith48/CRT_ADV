def previous_largest_optimal(inpt):
    stack=[]
    result=[]
    inp=inpt[::-1]
    for i in range(len(inp)-1,-1,-1):
        if not stack:
            result.append()
            stack.append(inp[i])
        else:
            while stack and inp[i]>=stack[-1]:
                stack.pop()
            if not stack:
                result.append(-1)
                stack.append(inp[i])
            else:
                result.append(stack[-1])
                stack.append(inp[i])
    return result

def stock_price(inpt):
    prev_largest_res = previous_largest_optimal(inpt)
    result=[]
    stack=[]

        
    

stock_price([10,4,5,90,80,72,91,95])