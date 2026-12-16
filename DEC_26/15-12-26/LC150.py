# 150. Evaluate Reverse Polish Notation

import math

tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
stack = []
stack = []

for char in tokens:
    if char not in ["+", "-", "*", "/"]:
        stack.append(int(char))
    else:
        y = stack.pop()
        x = stack.pop()
        if char == "+":
            stack.append(x + y)
        elif char == "-":
            stack.append(x - y)
        elif char == "*":
            stack.append(x * y)
        elif char == "/":
            result = abs(x) // abs(y)
            if (x < 0) != (y < 0):
                result = -result
            stack.append(result)
print(stack[-1]) 
