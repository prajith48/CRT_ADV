def merge_Sort(l):
    def divide(l):
        if len(l)<=1:
            return l
        mid=len(l)//2
        left=divide(l[:mid])
        right=divide(l[mid:])
        return merge(left,right)
    
    def merge(left, right):
        result = []
        i, j = 0, 0

        while i < len(left) and j < len(right):
            if left[i] > right[j]:
                result.append(right[j])
                j += 1
            else:
                result.append(left[i])
                i += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    return divide(l)


print(merge_Sort([15,3,6,4,7,2,3,0,1,5,6,4,7,8,9]))