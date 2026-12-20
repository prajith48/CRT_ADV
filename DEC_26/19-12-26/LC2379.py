def minimumRecolors(self, blocks, k):
    count={'W':0,'B':0}
    for i in range(0,k):
        count[blocks[i]]+=1
    c=count['W']
    for j in range(k,len(blocks)):
        count[blocks[j-k]]-=1
        count[blocks[j]]+=1
        c=min(c,count['W'])
    return c
