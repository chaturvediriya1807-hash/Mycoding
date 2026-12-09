num = int(input("enter the number: "))

if num%5==0 and num%10==0 :
    print("Divisible by both")
elif num%5==0 :
    print("Divisible by 5")
elif num%10 == 0:
        print("Divisible by 10")
else :
            print("Not divisible by 5 or 10")