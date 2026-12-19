numbers = [2, 4, 6, 2, 8, 4, 10, 6]

frequency = {}

for i in numbers:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

for key, value in frequency.items():
    if value > 1:
        print(key)