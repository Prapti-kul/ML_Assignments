# Q1. Create DataFrame and print basic information

import pandas as pd

# Create Dataset
data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Student DataFrame")
print(df)

print("\nShape :", df.shape)
print("Columns :", df.columns)
print("Data Types :")
print(df.dtypes)