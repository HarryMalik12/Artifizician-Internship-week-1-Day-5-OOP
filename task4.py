import json
students = [
    {"name": "haris", "roll_no": 1, "cgpa": 3.4},
    {"name": "haider", "roll_no": 2, "cgpa": 3.8},
    {"name": "Zain", "roll_no": 3, "cgpa": 3.1},
]
if __name__ == "__main__":
    with open("students.json", "w") as f:
        json.dump(students, f, indent=4) 
    print("Saved students.json")
    with open("students.json", "r") as f:
        loaded_students = json.load(f)
    print("Loaded back:")
    for student in loaded_students:
        print(student)
