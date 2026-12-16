stack=[]
top = -1
def push(item):
    global top
    stack.append(item)
    top += 1

def pop():
    global top
    if top == -1:
        print("Stack is empty")
    else:
        stack.pop()
        top -= 1

x=input()
opener=["<","{","[","("]
closer=[">","}","]",")"]

for i in x:
    if i in opener:
        push(i)
    if i in closer:
        if top>-1:
            top = top-1
        else:
            print("Not aligned")
            break

if top==-1:
    print("All perfectly alligned")
else:
    print("not aligned")