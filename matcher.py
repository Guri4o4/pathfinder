import numpy as np
import json
def load_data():
    with open("student_profile.json", "r") as f:
        students = json.load(f)
        
    with open("projects.json", "r") as f:
        projects = json.load(f)
        
    return students, projects


students, projects = load_data()
print(f"Student: {students['name']}")
print(f"Projects loaded: {len(projects)}")

def score_match(student, project):
    score = 0
    for interest in student["interest"]:
        if interest.lower() in [k.lower() for k in project["match_keywords"]]:
            score += 1
    for language in student["languages"]:
        if language.lower() in [l.lower() for l in project["languages"]]:
            score += 1
    return score
students, projects = load_data()

for project in projects:
    result = score_match(students, project)
    print(f"{project['title']} — score: {result}")
def get_recommendations(student, projects):
    scored = []
    for project in projects:
        score = score_match(student, project)
        scored.append((score, project))
    
    scored.sort(reverse=True, key=lambda x: x[0])
    
    return scored[:3]
students, projects = load_data()
recommendations = get_recommendations(students, projects)

print("\n--- TOP 3 RECOMMENDATIONS ---")
for score, project in recommendations:
    print(f"{project['title']} — match score: {score}")