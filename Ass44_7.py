# Q7. Bar Plot of Student Names vs Total Marks

import pandas as pd
import matplotlib.pyplot as plt

# Create Dataset
data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

# Calculate Total
df["Total"] = df["Math"] + df["Science"] + df["English"]

# Bar Plot
plt.bar(df["Name"], df["Total"])

plt.title("Total Marks by Student")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")

plt.show()
