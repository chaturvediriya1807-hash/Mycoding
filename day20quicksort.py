numbers = [7, 3, 9, 2, 5]

def partition(numbers, low, high):
    pivot = numbers[high]
    i = low - 1

    for j in range(low, high):
        if numbers[j] < pivot:
            i += 1
            numbers[i], numbers[j] = numbers[j], numbers[i]

    numbers[i + 1], numbers[high] = numbers[high], numbers[i + 1]

    return i + 1


def quick_sort(numbers, low, high):
    if low < high:
        pivot_index = partition(numbers, low, high)

        quick_sort(numbers, low, pivot_index - 1)
        quick_sort(numbers, pivot_index + 1, high)


quick_sort(numbers, 0, len(numbers) - 1)
print(numbers)