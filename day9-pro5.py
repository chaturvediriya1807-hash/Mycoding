nums =  [12, 45, 23, 67, 34]

def smallest(nums) :
    small = nums[0]

    for i in nums :
        if i < small :
            small = i

    return small

print("Smallest number is : ",smallest(nums))