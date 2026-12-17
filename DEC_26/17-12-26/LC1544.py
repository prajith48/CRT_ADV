def makeGood(s):
    stack=[]
    for i in s:
        if stack and abs(ord(i)-ord(stack[-1]))==32:
            stack.pop()
        else:
            stack.append(i)
        print(stack)
    
    print(''.join(stack)) 

makeGood("leEeetcode")
