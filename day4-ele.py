
bill = int(input("Enter electricity units: "))

if bill < 0:
    print("Invalid input")

elif bill <= 100:
    print("Low usage")

elif bill <= 200:
    print("Medium usage")

elif bill <= 300:
    print("High usage")

else:
    print("Very high usage")
