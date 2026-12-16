# str: [ABC[23]][89]
# IN: 0
# OUT: 8

def string_bracket_tracing(indx,inpt):
    stack=[]
    if (inpt[indx]).isalnum():
        for j in range(indx,len(inpt)+1):
            if j==']':
                print(j)
    else:
        for j in range(indx,len(inpt)+1):
            if inpt[j]=='[':
                stack.append(inpt[indx])
            else:
                if stack and stack[-1]=='[':
                    stack.pop()
                if not stack:
                    print(j) 
    
            
string_bracket_tracing(0,'[ABC[23]][89]')
