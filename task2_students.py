import requests
import matplotlib.pyplot as plt

# Fetch student marks from API
url = "http://127.0.0.1:5000/students"

response = requests.get(url, timeout=10)
response.raise_for_status()

students = response.json()

# Extract names and marks
names = [student["name"] for student in students]
marks = [student["score"] for student in students]

# Calculate average marks
average = sum(marks) / len(marks)

# Display student marks
print("Student Marks")
print("----------------")

for name, mark in zip(names, marks):
    print(name, ":", mark)

print("----------------")
print("Average Marks:", average)

# Create bar chart
plt.bar(names, marks)

plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")

# Display average line
plt.axhline(
    average,
    linestyle="--",
    label=f"Average: {average:.2f}"
)

plt.legend()
plt.tight_layout()
plt.show()
