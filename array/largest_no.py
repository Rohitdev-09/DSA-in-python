arr = [10, -43, 67, 98, 23, 50, -34]

# Method 1
largest = float("-inf")
for i in range (1, len(arr)) :
    if largest <= arr[i] :
        largest = arr[i] 
print(f"Largest no : {largest}")

# Method 2
largest = arr[0]
for i in range (1, len(arr)) :
    if largest <= arr[i] :
        largest = arr[i] 
print(f"Largest no : {largest}")
