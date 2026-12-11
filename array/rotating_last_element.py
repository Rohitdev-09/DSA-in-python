arr = [1,3,5,7,9,0,8,6,4,2,1]

n = len(arr)-1
# Method 1
arr[:] = [arr[-1]] + arr[0:n]
print(arr)

# Method 2
temp = arr[n]
for i in range (n, -1, -1) :
    arr[i] = arr[i-1]
arr[0] = temp

print(arr)