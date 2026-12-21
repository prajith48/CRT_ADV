def product_of_dgts(num):
    if num==0:
        return 1
    else:
        r=num%10
        num=num//10
        return r*product_of_dgts(num)

x=product_of_dgts(124)
print(x)