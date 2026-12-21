
      

try :
    number = int(input("Enter a number :  "))
    num = int(input("Enter a number : "))
    print(number/num)

except ValueError :
            print("Invalid Output")

except ZeroDivisionError :
           print("cannot divide by zero")

finally :
            print("Program completed")

      