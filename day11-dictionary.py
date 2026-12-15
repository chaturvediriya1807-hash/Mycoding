student = {
    "name": "Riya",
    "age": 21,
    "marks": 83
}

student["marks"] = 90
student["city"] = "Jaipur"

print(student["name"])
print(student["marks"])
print(student.get("city"))
print(len(student))