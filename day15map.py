numbers = [2, 4, 6, 8, 10]
def double(n):
    return n * 2

result = map(double, numbers)

print(list(result))