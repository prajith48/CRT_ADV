def prime(num,i):
    if i+1==num:
        return True
    if num%i==0:
        return False
    else:
        return prime(num,i+1)

x=prime(3,2)
print(x)