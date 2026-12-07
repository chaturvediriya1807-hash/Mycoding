num1 = float(input("enter : "))
num2 = float(input("eneter : "))

great = num1 > num2 
com = num1 == num2 
check = num1 %2 == 0

print(f"""
num 1 : {num1}
num2 : {num2}
great : {great}
com : {com}
check :{"Even" if num1 % 2 == 0 else "Odd"}""")