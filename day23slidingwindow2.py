numbers = [4, 2, 1, 7, 8, 1, 2]
k = 2
window_sum = sum(numbers[:k])
max_sum = window_sum

for i in range(k, len(numbers)):
    window_sum = window_sum - numbers[i-k] + numbers[i]

    if window_sum > max_sum:
        max_sum = window_sum

print(max_sum)