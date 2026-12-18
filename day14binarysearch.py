numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45]
target = 35
low=0
high=len(numbers)-1


while low<=high :
     mid= (high+low)//2

     if numbers[mid]== target :
        print("Target found : ",mid)
        break

     elif numbers[mid]>target :
        high=mid-1
        
    
     elif numbers[mid]<target :
        low=mid+1
        

else :
        print("Target not found")