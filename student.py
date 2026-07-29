students = []

def get_student_profile():
    name = input("Enter your name: ")

    student = {
        "name": name,
        "interest": [],
        "languages": {},
        "courses": []
    }

    # Interests
    while True:
        interest = input("Enter your interest (or 'done' to stop): ")
        if interest.lower() == "done":
            break
        if interest.strip() == "":
            continue
        student["interest"].append(interest)

    # Languages
    while True:
        language = input("Enter the language you know (or 'done' to stop): ")
        if language.lower() == "done" :
            break
        if language.strip() == "":
            continue
        level_input = input("Enter level (1. Beginner, 2. Medium, 3. Elite): ")

        if level_input == "1":
            level = "Beginner"
        elif level_input == "2":
            level = "Medium"
        elif level_input == "3":
            level = "Elite"
        else:
            level = level_input

        student["languages"][language] = level

    # Courses
    while True:
        course = input("Enter the course you have completed (or 'done' to stop): ")
        if course.lower() == "done":
            break
        student["courses"].append(course)

    return student
import json

profile = get_student_profile()
students.append(profile)

with open("student_profile.json", "w") as f:
    json.dump(profile, f, indent=2)

print(profile)
print("Profile saved successfully")