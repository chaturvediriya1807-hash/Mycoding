num = int(input("Enter the number: "))
total = 0

for i in range(1, num + 1):

    if i % 2 == 0:
        total = total + i

print("Sum of even numbers:", total)