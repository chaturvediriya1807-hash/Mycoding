try :
    age = int(input("Enter the age: "))

except ValueError:
       print("Invalid Text")

else :
    if age>=18 :
        print("Eligible")
    else :
        print("Not eligible")

finally :
       print("Check completed")
