numbers = [-5, 10, 0, 25, -2, 30, -10, 8]

def positive(numbers):
    count = 0

    for i in numbers:
        if i > 0:
            count = count + 1

    return count

print("Count of positive is:", positive(numbers))