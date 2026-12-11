numbers = [15, 22, 8, 45, 30, 11, 60, 5]

even = []
odd = []

print("Total elements:", len(numbers))

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Odd numbers:", odd)
print("Even numbers:", even)