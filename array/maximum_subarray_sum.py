arr = [-2,1,-3,4,-1,2,1,-5,4]

# Brute force
max = float("-inf")
for i in range (0,len(arr)) :
    sum = 0
    for j in range (i,len(arr)) :
        sum += arr[j]
        if sum > max :
            max = sum
print(max)
# T.c = O(N*N) and S.c = O(1)

# optimal
maxi = float("-int")
total = 0
for i in range (0, len(arr)) :
    total = total + arr[i]
    maxi = max(maxi, total)
    if total < 0 :
        total = 0
print(maxi)
# T.c = O(N) and S.c = O(1)