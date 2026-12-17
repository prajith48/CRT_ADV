def finalPrices(self, prices):
    stack=[]
    result=[]
    disc_prices=[0]*(len(prices))
    for i in range(len(prices)-1,-1,-1):
        while stack and stack[-1]>prices[i]:
            stack.pop()
        if not stack:
            result.append(-1)
        else:
            result.append(stack[-1])
        stack.append(prices[i])
    result=result[::-1]

    for i in range(len(prices)):
        if result[i]==-1:
            disc_prices[i]=prices[i]
        else:
            disc_prices[i]=prices[i]-result[i]
    return disc_prices
