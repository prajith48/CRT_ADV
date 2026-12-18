def no_of_unclosed_brackets(s):
    openers={
        '{':'}','(':')','[':']'
    }
    stack=[]
    for i in s:
        if stack and openers[stack[-1]]==i:
            stack.pop()
        else:
            stack.append(i)
        print( ''.join(stack))

s='}([(]'
no_of_unclosed_brackets(s)
