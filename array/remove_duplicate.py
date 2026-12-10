arr = [1,2,2,3,4,5,6,7,8,9]

# Method 1 Brute force  
duplicate = {}
for i in range (len(arr)) :
    duplicate[arr[i]] = 0
j=0
for k in duplicate :
    arr[j] = k
    j+=1
print(f"unique element {j}")

print(arr)
# T.c = O(2N) ~ O(N) and S.c = O(N)

# Method 2 
i = 0
j = i+1
while j<len(arr) :
    if arr[i] != arr[j] :
        i = i+1
        arr[i], arr[j] = arr[j], arr[i]
    j+=1
print(f"unique element {i+1}")
print(arr)
# T.c = O(N) and S.c = O(1)