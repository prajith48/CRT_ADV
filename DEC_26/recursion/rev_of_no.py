import math

#WITHOUT RECURSION
def reverse_num(n):
    if n == 0:
        print(0)
        return
    p = 10 ** math.floor(math.log10(n))
    rev = 0
    while n > 0:
        r = n % 10
        n = (n-r)/ 10
        rev += r * p    
        p = p // 10
    print(rev)


#WITH RECURSION
def reverse_num_recursion(n):
    def reverse(n,p,rev):
        if n<=0:
            print(rev)
        else:
            r = n % 10
            n = (n-r)/ 10
            rev += r * p    
            p = p // 10
            return reverse(n,p,rev)
    p = 10 ** math.floor(math.log10(n))
    reverse(n,p,0)

reverse_num_recursion(12345)

