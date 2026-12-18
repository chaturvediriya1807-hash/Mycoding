numbers = [10, 25, 8, 45, 30, 45, 20]
largest=numbers[0]
second = None

for i in numbers :
    if i>largest :
        second = largest
        largest = i
    elif second is None or(i<largest and i>second) :
         second=i

print("Second largest number is: ",second)


        