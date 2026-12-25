def heapify(numbers, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and numbers[left] > numbers[largest]:
        largest = left

    if right < n and numbers[right] > numbers[largest]:
        largest = right

    if largest != i:
        numbers[i], numbers[largest] = numbers[largest], numbers[i]
        heapify(numbers, n, largest)


def heap_sort(numbers):
    n = len(numbers)

    
    for i in range(n // 2 - 1, -1, -1):
        heapify(numbers, n, i)

   
    for i in range(n - 1, 0, -1):
        numbers[0], numbers[i] = numbers[i], numbers[0]
        heapify(numbers, i, 0)


numbers = [40, 70, 60, 20, 30]

heap_sort(numbers)
print(numbers)