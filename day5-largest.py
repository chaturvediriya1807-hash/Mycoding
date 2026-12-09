num1 = int(input("Enter the number: "))
num2 = int(input("Enter the number: "))
num3 = int(input("Enter the number: "))



if  num1 == num2 == num3 :
    print("All numbers are equal")

elif num1 >=num2 and num1>=num3 :
    print(f"num1 :{num1}")
elif num2>=num1 and num2>=num3 :
    print(f"num2 :{num2}")
elif num3>=num2 and num3>=num1 :
        print(f"num3 :{num3}") 
else :
    print("no largest")