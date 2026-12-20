def count(n):
    if n == 6:
        return

    print(n)
    count(n + 1)

count(1)