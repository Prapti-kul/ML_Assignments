# Q3. Group students by Gender and calculate average marks

import pandas as pd

# Create Dataset
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95],
    "Gender": ["F", "M", "M"]
})

print("Original Dataset")
print(df)

# Group By Gender
average = df.groupby("Gender")[["Math", "Science", "English"]].mean()

print("\nAverage Marks by Gender")
print(average)