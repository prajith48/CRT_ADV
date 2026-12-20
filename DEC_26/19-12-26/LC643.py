def findMaxAverage(nums, k):
    sum,mx=0,0
    for i in range(0,k):
        sum+=nums[i]
    mx+=sum
    for i in range(1,len(nums)-k+1):
        sum-=nums[i-1]
        sum+=nums[i+k-1]
        mx=max(sum,mx)
    return float(m)/k

