# Q14. Plot a Pie Chart of Bob's Subject Marks

import pandas as pd
import matplotlib.pyplot as plt

# Create Dataset
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
})

# Get Bob's Marks
bob = df[df["Name"] == "Bob"][["Math", "Science", "English"]].values.flatten()

labels = ["Math", "Science", "English"]

# Pie Chart
plt.pie(bob, labels=labels, autopct="%1.1f%%")

plt.title("Bob's Subject Wise Distribution")

plt.show()