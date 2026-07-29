# Step 1 — Welcome. Print a clean intro so the user knows what PATHFINDER is. One or two lines.
# Step 2 — Collect the student. Call your get_student_profile() function from student.py. This is already built. You just import it and run it.
# Step 3 — Load the projects. Call your load_data() — or just load projects.json. Already built.
# Step 4 — Match. Call get_recommendations(student, projects). Already built and working.
# Step 5 — Show results. Print the top 3 projects nicely — title, score, maybe the description
from student import get_student_profile
from matcher import get_recommendations, load_data
print("""welcome !  to pathfinder this is the platform in which you can find purpose of IT,
      by getting some valuable projects according to your previous knowledge of IT and courses you have done
      project will be recommended and also shown interest in certain sector of IT is there, let Gooo!! """)

student=get_student_profile()
ignore_student, projects = load_data()
recommendations =get_recommendations(student,projects)
for recommendation in recommendations:
    print("\n--- YOUR TOP 3 PROJECT RECOMMENDATIONS ---\n")
for score, project in recommendations:
    print(f"★ {project['title']} (match score: {score})")
    print(f"   {project['description']}")
    print(f"   Languages: {', '.join(project['languages'])}")
    print(f"   Level: {project['level']}")
    print()

