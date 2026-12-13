numbers = [10, 50, 20, 40, 30]

def second_smallest(numbers):
    smallest = numbers[0]
    second = None

    for i in numbers:
        if i < smallest:
            second = smallest
            smallest = i

        elif second is None or (i > smallest and i < second):
            second = i

    return second

print("Second smallest:", second_smallest(numbers))

