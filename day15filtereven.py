numbers = [10, 15, 20, 25, 30, 35, 40, 45]
result = filter(lambda n: n % 2 != 0 ,numbers)

print(list(result))