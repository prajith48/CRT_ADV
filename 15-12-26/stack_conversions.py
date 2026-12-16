
def infix_to_postfix(inp):
    priority={
        "^":4,
        "*":3,
        "/":3,
        "+":2,
        "-":2,
        ")":1  
    }
    output=""
    stack=[]
    top=-1
    for i in inp:
        if i.isalnum():
            output+=i
        elif i=="(":
            stack.append(i)
        elif i==")":
            while stack and stack[top]!="(":
                output+=stack.pop()
            stack.pop()
        else:
            while stack and stack[top]!='(' and priority[stack[top]]>=priority[i]:
                output+=stack.pop()
            stack.append(i)
    
    while stack:
        output+=stack.pop()
    print(output)


def infix_to_prefix(inp):
    priority={
        "^":4,
        "*":3,
        "/":3,
        "+":2,
        "-":2,
        ")":1  
    }

infix_to_postfix('((A/B+C)*(x^y))')