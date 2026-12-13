numbers = [10, 50, 20, 40, 30]

largest = numbers[0]
second = None

for i in numbers:

    if i > largest:
        second = largest
        largest = i

    elif second is None or (i < largest and i > second):
        second = i

print("Largest number:", largest)
print("Second largest:", second)
