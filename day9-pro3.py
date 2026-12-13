numbers = [10, 20, 30, 40, 50]

def sum_list(numbers):
    total = 0

    for i in numbers:
        total = total + i

    return total

print("Total sum:", sum_list(numbers))    