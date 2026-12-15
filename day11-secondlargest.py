numbers = [12, 45, 8, 67, 23, 90, 34]
largest = numbers[0]
second = None 

for i in numbers :
    if i > largest :
        second = largest
        largest = i
    elif  second is None or (i>second and i <lagrest) :
        second = i

print("largest number is: ",largest)
print("second largest number is: ",second)