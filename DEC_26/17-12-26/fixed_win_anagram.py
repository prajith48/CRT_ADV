def fixed_win_anagram(s,inp):
    freq={}
    k=len(inp)
    main_count=0
    for i in inp:
        if i not in freq:
            freq[i]=1
        else:
            freq[i]+=1
    
    for i in range(0,k):
        temp=freq
        if s[i] in temp:
            temp[s[i]]=temp[s[i]]-1
    
    if all(v == 0 for v in temp.values()):
        main_count += 1
    
    for i in range(1,len(s)-k+1):
        j=i+k-1
        if s[i-1] in temp:
            temp[s[i-1]]+=1
        if s[j] in temp:
            temp[s[j]]-=1
        if all(v == 0 for v in temp.values()):
            main_count += 1
    
    print(main_count)

s='daaad'
inp='daa'
fixed_win_anagram(s,inp)