# Q11. Normalize the Math scores using Min-Max Scaling

import pandas as pd

# Create Dataset
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
})

print("Original DataFrame")
print(df)

# Min-Max Scaling
df["Math_Norm"] = (df["Math"] - df["Math"].min()) / (df["Math"].max() - df["Math"].min())

print("\nNormalized Math Scores")
print(df[["Name", "Math", "Math_Norm"]])