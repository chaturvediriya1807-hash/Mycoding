numbers = [1, 2, 3, 4,  6, 7, 8, 9, 10]
add_1= 0
add_2= 0
numsum = 0

for i in range(1,11)  :
    add_1 = add_1+i

for i in numbers :
    add_2 = add_2 +i

numsum=add_1-add_2

print(numsum)
