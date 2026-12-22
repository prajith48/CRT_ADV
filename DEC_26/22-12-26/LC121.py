def maxProfit(self, prices):
    def lse(l):
        stack=[]
        r=[]
        for i,val in enumerate(l):
            if not stack:
                stack.append(l[i])
            else:
                if stack[-1]>=val:
                    stack.append(val)
            r.append(stack[-1])
        return r

    def rle(l):
        stack=[]
        r=[]
        for i in range(len(l)-1,-1,-1):
            if not stack:
                stack.append(l[i])
            else:
                if stack[-1]<=l[i]:
                    stack.append(l[i])
            r.append(stack[-1])
        return r[::-1]
    
    best_buy=lse(prices)
    best_sell=rle(prices)
    mx=0
    r=[]
    for i in range(len(prices)):
        r.append(best_sell[i]-best_buy[i])
    return max(r)