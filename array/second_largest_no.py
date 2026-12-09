arr = [10, -43, 67, 98, 23, 50, -34]

# Method 1
largest = arr[0]
for i in range (0, len(arr)) :
    if arr[i] >= largest :
        largest = arr[i]
skip = arr.index(largest)
s_largest = arr[0]
for i in range (0, len(arr)) :
    if i == skip :
        continue
    if arr[i] >= s_largest :
        s_largest = arr[i]
print(f"second largest : {s_largest}")
# T.c = O(2N) ~ O(N) and S.c = O(1) 


# Method 2
largest = float("-inf")
for i in range (0, len(arr)) :
    if arr[i] >= largest :
        largest = arr[i]
s_largest = float("-inf")
for i in range (0, len(arr)) :
    if arr[i] >= s_largest and arr[i] != largest :
        s_largest = arr[i]
print(f"second largest : {s_largest}")
# T.c = O(2N) ~ O(N) and S.c = O(1) 


# Method 3
arr.sort()
print(f"second largest : {arr[-2]}")
# T.c = O(N log N) and S.c = O(1)


# Method 4 (Best Solution)
largest = float("-inf")
s_largest = float("-inf")
for i in range (0, len(arr)) :
    if arr[i] >= largest :
        s_largest = largest
        largest = arr[i]
print(f"second largest : {s_largest}")
# T.c = O(N) and S.c = O(1) 