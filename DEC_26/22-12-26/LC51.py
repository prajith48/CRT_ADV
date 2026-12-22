#N-Queens
n=10
cols=set()
diag1=set()
diag2=set()
board = [["."] * n for _ in range(n)]
res=[]

def solve(row):
    if row == n:
        res.append(["".join(i) for i in board])
        return

    for col in range(n):
        if col in cols or  row-col in diag1 or row+col in diag2 :
            continue
        else:
            cols.add(col)
            diag1.add(row-col)
            diag2.add(row+col)
            board[row][col]="Q"
            solve(row+1)
            board[row][col]="."
            cols.remove(col)
            diag1.remove(row-col)
            diag2.remove(row+col)
            
solve(0)
print(*res)
    