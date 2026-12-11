arr = [1,2,3,4,5,6,7,8,9]
k = 3       # rotate last 3 element like [7, 8, 9, 1, 2, 3, 4, 5, 6]

# Method 1
n = len(arr) - 1
for i in range (k) :
    arr[:] = [arr[n]] + arr[:n]
print(arr)
# T.c = O(Nxk) and S.c = O(N)

# Method 2
m = len(arr)
arr[:] = arr[m-k :] + arr[ : m-k]
print(arr)
# T.c = O(N) and S.c = O(1)

# Method 2
def reverse (arr, left, right) :
    while left<right :
        arr[left], arr[right] = arr[right], arr[left]
        left+=1
        right-=1
reverse(arr,0,n-k)
reverse(arr,n-k+1,n)
reverse(arr,0,n)
print(arr)
# T.c = O(N) and S.c = O(1)
