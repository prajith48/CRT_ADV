def factorial(n):
    if n<=1:
        return 1
    else:
        return factorial(n-1)*n

x=factorial(3)   
print(x)
