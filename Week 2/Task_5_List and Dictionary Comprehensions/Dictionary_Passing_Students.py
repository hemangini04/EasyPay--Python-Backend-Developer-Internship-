students = {
    "Hemangini": 85,
    "Priya": 30,
    "Neha": 76,
    "Pooja": 25,
    "Riya": 90
}

passed_students = {
    name: marks
    for name, marks in students.items()
    if marks >= 35
}

print("All Students:", students)
print("Passed Students:", passed_students)