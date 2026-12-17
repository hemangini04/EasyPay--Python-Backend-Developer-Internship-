#Program 14: Calculate the total marks using a dictionary

marks = {
    "Python": 85,
    "Java": 90,
    "SQL": 80
}

total = sum(marks.values())

print("Total marks:", total)
print("Percentage:", total / len(marks))