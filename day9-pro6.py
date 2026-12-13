numbers = [10, 15, 20, 25, 30, 35, 40]

def even_out(numbers) :
    count = 0

    for i in numbers :
        if i%2==0 :
            count = count+1 

    return count 

print("Count of even numebr is : ", even_out(numbers))        