text = "programming"

frequency ={}
for char in text :
    print(char)
    if char in frequency :
       frequency[char] += 1
    
    else :
        frequency[char] =1

print(frequency)