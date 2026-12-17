arr = [1,6,8,3,5,0,9,2]
target = 15

# Method 1
n = len(arr)
for i in range (0,n-1) :
    for j in range (i+1, n) :
        if arr[i] + arr[j] == target :
            print(arr[i], arr[j]) 
# T.c = O(N*N) and S.c = O(1)

# Method 2
hash_map = {}
for i in range (0,n) :
    remaining = target - arr[i]
    if remaining in hash_map :
        print(arr[hash_map[remaining]], arr[i])
    else :
        hash_map[arr[i]] = i
# T.c = O(N) and S.c = O(N)