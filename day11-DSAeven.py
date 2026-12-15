numbers = [12, 7, 8, 15, 20, 33, 40, 11]
count_even = 0
count_odd = 0


for i in numbers :
    if i%2==0 :
        count_even = count_even +1 
    else :
        count_odd = count_odd +1 

print("count of even is : ",count_even)
print("count of odd is : ",count_odd)