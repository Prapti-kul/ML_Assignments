# Q13. Group students by Gender and calculate average marks

import pandas as pd

# Create Dataset
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95],
    "Gender": ["F", "M", "M"]
})

# Average Marks by Gender
average = df.groupby("Gender")[["Math", "Science", "English"]].mean()

print("Average Marks by Gender")
print(average)