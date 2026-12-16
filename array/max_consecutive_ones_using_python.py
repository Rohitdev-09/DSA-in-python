arr = [1,1,0,1,0,1,1,1,0,1,1,0]

count = 0
max = 0
for i in range (len(arr)-1) :
    if arr[i] == 1 :
        count += 1
        if count > max :
            max = count
    else :
        count = 0
print(max)
# T.c = O(N) and S.c = O(1)