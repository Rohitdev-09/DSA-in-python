arr = [1,0,9,8,7,0,5,4,0,3,4]

# Method 1 
temp = []
for i in range (len(arr)) :
    if arr[i] != 0 :
        temp.append(arr[i])
for i in range (0, len(temp)) :
    arr[i] = temp[i]
for i in range (len(temp), len(arr)) :
    arr[i] = 0
print(arr)
# T.c = O(2N) ~ O(N) and S.c = O(N)


# Method 2
j = 0
for i in range (len(arr)) :
    if arr[i] != 0 :
        arr[i], arr[j] = arr[j], arr[i]
        j+=1
print(arr)
# T.c = O(N) and S.c = O(1)