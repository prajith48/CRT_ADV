def max_unq_chr_sliding_win(s):
    i,j,mx=0,0,0
    while j<len(s):
        if len(s[i:j])==len(set(s[i:j])):
            j+=1
        else:
            mx=max(mx,len(s[i:j-1]))
            i+=1
    mx=max(mx,len(s[i:j]))
    print(mx)

s='abcdefg'
max_unq_chr_sliding_win(s)
