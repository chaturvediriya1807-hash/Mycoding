word = "Programming"
count = 0 
consonant = 0

for i in word :
    if i in  "aeiou" :
       count = count+1

    elif i.isalpha() :
       consonant = consonant+1
       print(i) 

print("Total vowels are: ",count)
print("Total Consonants are: ",consonant)