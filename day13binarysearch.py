numbers = [10, 20, 30, 40, 50, 60, 70]
target = 25

low = 0
high = len(numbers)-1

while low <= high:
    mid = (low + high) // 2

    if numbers[mid] == target:
        print("Target found at index", mid)
        break

    elif numbers[mid] < target:
        low=mid+1

    elif numbers[mid] >target :
       high=mid-1

else :
        print("Target not found")
    

