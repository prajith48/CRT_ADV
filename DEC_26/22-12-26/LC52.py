#N-QUEENS 2
n=4
def totalNQueens(n):
    cols=set()
    diag1=set()
    diag2=set()
    count=[0]
    if n==1:
        return 1
    if n>1 and n<4:
        return 0
    def solve(row):
        if row==n:
            count[0]+=1
            return
        for i in range(n):
            if i in cols or row-i in diag1 or row+i in diag2:
                continue
            else:
                cols.add(i)
                diag1.add(row-i)
                diag2.add(row+i)
                solve(row+1)
                cols.remove(i)
                diag1.remove(row-i)
                diag2.remove(row+i)
    
    solve(0)
    return count[0]

            
