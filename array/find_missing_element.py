arr = [5,4,1,2,0]

# Method 1
def missing_no() :
    for i in range (len(arr)+1) :
        for j in range (len(arr)) :
            if arr[j] == i :
                break
        else :
            print(i)
missing_no()
# T.c = O(N*N) and S.c = O(1)

# Method 2
storage = {}
for i in range (0, len(arr)+1) :
    storage[i] = 0
for i in arr :
    storage[i] = 1
for k,v in storage.items() :
    if v == 0 :
        print(k)
# T.c = O(3N) and S.c = O(N)

# Method 3
n = len(arr)
total = (n * (n+1)) // 2
sum = 0
for i in range (n) :
    sum += arr[i]
ans = total - sum
print(ans)
# T.c = O(N) and S.c = O(1)