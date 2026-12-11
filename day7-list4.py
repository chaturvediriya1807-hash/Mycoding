numbers = [12, 45, 8, 90, 33, 67, 20, 5]
large = numbers[0]
second = None

for i in numbers :
   if i>large :
      large = second
      large = i 
   elif second is None or (i < large and i > second):
    second = i
print("Largest number is: ", large)
print("second largest number is: ",second)