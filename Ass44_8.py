# Q8. Line Chart of Alice's Marks

import pandas as pd
import matplotlib.pyplot as plt

# Create Dataset
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
}

df = pd.DataFrame(data)

# Get Alice's Marks
alice_marks = df[df["Name"] == "Alice"][["Math", "Science", "English"]].values.flatten()

subjects = ["Math", "Science", "English"]

# Line Chart
plt.plot(subjects, alice_marks, marker="o")

plt.title("Alice's Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.grid(True)

plt.show()