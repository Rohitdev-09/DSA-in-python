arr = [1,2,5,7,8,9,3,4,5,0,20,60,45,76,90]

target = int(input("Enter search value : "))
for i in range (len(arr)) :
    if arr[i] == target :
        print(i)
        break
else :
    print("-1")
