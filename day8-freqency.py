numbers = [2, 3, 2, 5, 3, 2, 7, 5]

for i in numbers:
    count = 0

    for j in numbers:
        if i == j:
            count = count + 1

    print(i, "appears", count, "times")