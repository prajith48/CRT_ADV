def fun1(x,num):
    if x<=num:
        print(x,end='\t')
        x+=1
        fun1(x,num)
    else:
        print()
        return
        
def fun2(x,num):
    if x<=num:
        print(x,end='\t')
        fun2(x+1,num)
    else:
        print()
        return

def fun3(x,num):
    if x>num:
        print()
        return
    print(x,end='\t')
    fun3(x+1,num)

def fun4(x,num):
    if x<=num:
        print(x,end='\t')
        return fun4(x+1,num)
    else:
        print()
        return

def fun5(num,i):
    if i==num+1:
        return
    fun5(num,i+1)
    print(i)

def fun6(num,i):
    if i==n:
        return
    print(num-i)
    fun6(num,i+1)

def fun7(num,i):
    if i==n:
        return
    print(num-i)
    fun7(num-1,i)

fun1(1,5)
fun2(1,5)
fun3(1,5)
fun4(1,5)
fun5(5,1)
fun6(5,1)
fun7(5,1)



