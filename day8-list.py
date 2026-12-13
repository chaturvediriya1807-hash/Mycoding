numbers = [-5, -10, -2, -8, -1]
large = numbers[0]
second = None

for i in numbers :
   if i>large :
      second = large
      large = i 
   elif second is None or (i < large and i > second):
    second = i
print("Largest number is: ", large)
print("second largest number is: ",second)