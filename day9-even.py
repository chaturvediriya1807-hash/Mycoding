numbers = [12, 5, 8, 20, 3, 15]
num =[]
 
def find_even(numbers) :

    for i in numbers :
       if i%2==0 :
         num.append(i)

        
    return num

print(find_even(numbers))
