word = "programming"
frequency = {}
for char in word:
    print(char)
    if char in frequency:
       frequency[char] = frequency[char] + 1
        

    else:
         frequency[char]=1
print(frequency)