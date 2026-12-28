numbers = [2, 1, 3, 2, 4, 1, 1]
target = 6

left = 0
window_sum = 0
min_length = float('inf')

for right in range(len(numbers)):

    window_sum += numbers[right]

    while window_sum >= target:

        current_length = right - left + 1

        min_length = min(min_length, current_length)

        window_sum -= numbers[left]

        left += 1

print(min_length)