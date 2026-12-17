#Program 13: Store and display student information using a dictionary

student = {
    "name": "Rahul",
    "age": 22,
    "course": "MCA",
    "city": "Pune"
}

for key, value in student.items():
    print(key, ":", value)