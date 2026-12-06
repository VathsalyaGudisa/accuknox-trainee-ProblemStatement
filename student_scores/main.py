
import requests
import matplotlib.pyplot as plt

# Fetch student scores from the API
url = "http://127.0.0.1:5000/students"

response = requests.get(url)
students = response.json()

# Extract names and scores
names = [student["name"] for student in students]
scores = [student["score"] for student in students]

# Calculate average score
average = sum(scores) / len(scores)

print("Student Scores:")

for student in students:
    print(student["name"], ":", student["score"])

print("\nAverage Score:", round(average, 2))

# Generate bar chart
plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Scores")
plt.ylim(0, 100)

plt.savefig("student_scores/student_scores.png")
plt.show()
