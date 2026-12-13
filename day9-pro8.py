numbers = [10, 20, 30, 40, 50]
reversed_numbers = []

def reverse_list(numbers) :
    reversed_numbers = []

    for i in range(len(numbers)-1, -1, -1):
        reversed_numbers.append(numbers[i])

    return reversed_numbers

print("Reverse list : ",reverse_list(numbers))

 