numbers = [10, 25, 30, 45, 50]
target = 100

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index", i)
    else :
        print("Element not found")
        break