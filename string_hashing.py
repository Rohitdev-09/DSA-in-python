string = "qwertyuiopasdfghjklzxcvbnmlkjhgfdsazserfvghujnjk"
value = ["r", "o", "h", "i", "t"]

# Brute Force  
dict = {}
for ch in value :
    count = 0
    for char in string :
        if char == ch :
            count += 1
    dict[ch] = count
print(dict)
# T.c = O(n x m) and S.c = O(M)
  
# Hashing using Frequency Array    
dict = [0]*26
for ch in string :
    ascii = ord(ch) 
    index = ascii-97
    dict[index] += 1
for ch in value :
    ascii = ord(ch)
    index = ascii-97
    print(dict[index])
# T.c = O(n + m) and S.c = O(1)

# Hashing using Dictionary    
dict = {}
for ch in string :
    if ch in dict :
        dict[ch] += 1
    else :
        dict[ch] = 1
for ch in value :
    print(dict.get(ch,0))
# T.c = O(n + m) and S.c = O(k)

