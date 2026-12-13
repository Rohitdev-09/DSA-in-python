arr1 = [1,1,1,2,4,6,7]
arr2 = [1,2,3,6,7,8,9,10]
result = []

i,j = 0,0
while i<len(arr1) and j<len(arr2) :
    if arr1[i] < arr2[j] :
        value = arr1[i]
        i+=1
    elif arr2[j] < arr1[i]:
        value = arr2[j]
        j+=1
    else :
        value = arr1[i]
        i+=1
        j+=1
    if not result or result[-1] != value :
        result.append(value)
if i<len(arr1) :
    while i<len(arr1) :
        if not result or result[-1] != arr1[i] :
            result.append(arr1[i])
        i+=1
if j<len(arr2) :
    while j<len(arr2) :
        if not result or result[-1] != arr2[j] :
            result.append(arr2[j])
        j+=1
print(result)
# T.c = O(N+M) and S.c = O(1)/O(N+M)