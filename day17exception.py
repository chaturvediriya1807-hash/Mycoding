try :
    number = int(input("Enter a number: "))
    print(100/number)

except ZeroDivisionError :
           print("Cannot divide by zero")

except ValueError :
           print("Please enter a valid number")
