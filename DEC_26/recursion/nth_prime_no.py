def nth_prime(k):
    def isprime(num,i):
        if i+1==num:
            return True
        if num%i==0:
            return False
        else:
            return isprime(num,i+1)
    j=2
    count=0
    while(True):
        if isprime(j,2):
            if (count<k):
                count+=1
        if count==k-1:
            print(j)
            break
        j+=1
    
nth_prime(5)
