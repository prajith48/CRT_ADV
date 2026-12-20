def numOfSubarrays(self, arr, k, threshold):
    s=sum(arr[:k])
    t=threshold*k
    c=1 if s>=t else 0
    for j in range(k,len(arr)):
        s+=arr[j]-arr[j-k]
        if s>=t:
            c+=1
    return c