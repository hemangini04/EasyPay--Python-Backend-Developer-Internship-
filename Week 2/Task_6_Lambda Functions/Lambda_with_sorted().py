students = [
    ("Hemangini", 85),
    ("Priya", 90),
    ("Neha", 76)
]

result = sorted(students, key=lambda student: student[1])

print(result)