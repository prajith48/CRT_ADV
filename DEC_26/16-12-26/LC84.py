
def largest_reactangles_in_hist_bruteforce(inp):
    
    def prev_largest(val,l):
        count=0
        l1=l[::-1]
        for i in l1:
            if i<val:
                break
            else:
                count+=1
        return count
    
    def next_greatest(val,l):
        count=0
        for i in l:
            if i<val:
                break
            else:
                count+=1
        return count

    result=[]
    for i in range(0,len(inp)):
        result.append(inp[i]*((next_greatest(inp[i],inp[i:]))+(prev_largest(inp[i],inp[:i]))))
    
    print(inp)
    print(result)
    print(max(result))

def largest_reactangles_in_hist_optimal(inp):

    def nse_indx(l):
        stack=[]
        result=[]

        for i in range(len(l)-1,-1,-1):
            if not stack:
                result.append(-1)
                stack.append(i)
            else:
                while stack and l[i]<l[stack[-1]]:
                    stack.pop()
                if not stack:
                    result.append(-1)
                    stack.append(i)
                else:
                    result.append(stack[-1])
                    stack.append(i)
        nse_result=result[::-1]
        return nse_result
    def pse_indx(l):

        stack=[]
        result=[]

        for i in range(0,len(l)):
            if not stack:
                result.append(-1)
                stack.append(i)
            else:
                while stack and l[i] <= l[stack[-1]]:
                    stack.pop()
                if not stack:
                    result.append(-1)
                    stack.append(i)
                else:
                    result.append(stack[-1])
                    stack.append(i)
        return result
    
    nse_result=nse_indx(inp)
    pse_result=pse_indx(inp)
    max_area=0
    for i in range(len(inp)):
        right=nse_result[i] if nse_result[i] != -1 else len(inp)
        width = right - pse_result[i] - 1
        area = inp[i]*width
        if max_area<area:
            max_area=area
    return max_area

l=[2,9,6,7,1,4,3,7]
largest_reactangles_in_hist_optimal(l)


