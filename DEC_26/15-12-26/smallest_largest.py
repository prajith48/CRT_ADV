def next_greatest_bruteforce(inp):
    def next_greatest(x, a):
        val=-1
        for i in a:
            if i>x:
                val=i
                break
        return val

    new_list=[]

    for j in inp:
        new_list.append(next_greatest(j,inp[inp.index(j):]))
    print(inp)
    print(new_list)

def next_gratest_optimal(inp):
    stack=[]
    result=[]
    for i in range(len(inp)-1,-1,-1):
        if not stack:
            result.append(-1)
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
    print(result[::-1])
        
def next_Smallest_brutefroce(l):
    def next_smallest(x, a):
            val=-1
            for i in a:
                if i<x:
                    val=i
                    break
            return val

    inp=l.copy()
    new_list=[]
    for j in inp:
        new_list.append(next_smallest(j,inp[inp.index(j):]))
        inp=inp[inp.index(j):]
    print(l)
    print(new_list)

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

def previous_largest_optimal(inpt):
    stack=[]
    result=[]
    inp=inpt[::-1]
    for i in range(len(inp)-1,-1,-1):
        if not stack:
            result.append(-1)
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
    print(result)

def previous_smallest_optimal(inpt):
    stack=[]
    result=[]
    inp=inpt[::-1]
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
    print(result)

l=[5,6,14,19,16,24,1,2,19]
next_greatest_bruteforce(l)
next_gratest_optimal(l)
next_Smallest_brutefroce(l)
next_smallest_optimal(l)
previous_largest_optimal(l)
previous_smallest_optimal(l)