
try :
     a = int(input("Enter a number: "))
     b = int(input("Enter a number: "))
     print(a/b)

except ValueError :
       print("Invalid Value")

except ZeroDivisionError :
       print("Cannot divided by zero")

else :
    print(a/b)

finally :
      print("Program finished")