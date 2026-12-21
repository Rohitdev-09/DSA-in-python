# merging two sorted array 
left = [1,3,4,5,7,8 ]
right = [1,2,4,6,8,9]
def merge (left, right) :
    result = []
    i,j = 0,0
    n,m = len(left), len(right)
    while i<n and j<m :
        if left[i] <= right[j] :
            result.append(left[i])
            i+=1
        else :
            result.append(right[j])
            j+=1
    if i<n :
        while i<n :
            result.append(left[i])
            i+=1
    if j<m :
        while j<m :
            result.append(right[j])
            j+=1
    return result

print(merge(left, right))

# merge sort
arr = [9,7,6,4,3,2,2,5,6,0,7,6,5,4,2,3,4,2]
def merge_sort (arr) :
    if len(arr) <= 1 :
        return arr
    mid = len(arr) // 2
    left_arr = arr[ : mid]
    right_arr = arr[mid : ]
    left = merge_sort(left_arr)
    right = merge_sort(right_arr)
    def merge (left, right) :
        result = []
        i,j = 0,0
        n,m = len(left), len(right)
        while i < n and j < m :
            if left[i] <= right[j] :
                result.append(left[i])
                i+=1
            else :
                result .append(right[j])
                j+=1
        if i < n :
            while i < n :
                result.append(left[i])
                i+=1
        if j <m :
            while j < m :
                result.append(right[j])
                j+=1
        return result
    return merge(left,right)
        
print(merge_sort(arr))

# T.c = O(NlogN) and S.c = O(1)