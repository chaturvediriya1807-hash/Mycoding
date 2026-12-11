numbers = [12, 45, 8, 90, 33, 67, 20, 5]

large = numbers[0]
least = numbers[0]

for i in numbers:
    if i > large:
        large = i

    if i < least:
        least = i

print("Largest number is:", large)
print("Smallest number is:", least)