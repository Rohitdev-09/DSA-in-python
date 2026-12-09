arr = [1,2,3,4,3,7,5,3,6,4,3,9,6,5,4,3,2]

def is_sorted(arr):
    for i in range(0, len(arr)-1):
        if arr[i] > arr[i+1]:
            return False
    return True

print(is_sorted(arr))