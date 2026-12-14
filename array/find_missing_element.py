arr = [5,4,2,0]
def missing_no() :
    for i in range (len(arr)+1) :
        for j in range (len(arr)) :
            if arr[j] == i :
                break
        else :
            print(i)

missing_no()