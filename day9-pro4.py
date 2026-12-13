numbers = [12, 45, 23, 67, 34]

def largest(List):
    large = List[0]

    for i in List:
        if i > large:
            large = i

    return large

print("Largest number in list is:", largest(numbers))
    