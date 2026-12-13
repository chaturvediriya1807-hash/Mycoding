def student_result(maths, science, english):
    if maths < 0 or maths > 100 or science < 0 or science > 100 or english < 0 or english > 100:
        return "Invalid Marks"

    total = maths + science + english
    average = total / 3

    if average >= 40:
        result = "Pass"
    else:
        result = "Fail"

    return total, average, result


total, average, result = student_result(80, 70, 90)

print("Total:", total)
print("Average:", average)
print("Result:", result)
print(student_result(30,35,40))
print(student_result(110,50,60))