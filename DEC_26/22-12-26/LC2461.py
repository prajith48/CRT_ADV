def maximumSubarraySum(nums, k):
    t={}
    s,mx=0,0
    for i in range(0,k):
        t[nums[i]]=t.get(nums[i],0)+1
        s+=nums[i]
    if len(t)==k:
        mx=s

    for j in range(k,len(nums)):
        s-=nums[j-k]
        t[nums[j-k]]-=1

        if t[nums[j-k]]==0:
            del t[nums[j-k]]
        
        t[nums[j]]=t.get(nums[j],0)+1
        s+=nums[j]

        if len(t)==k:
            mx=max(s,mx)
        
        
        print(t,s,mx)
    print(mx)

maximumSubarraySum([1,5,4,2,9,9,9],3)