# Q2. Create Gender column and perform One-Hot Encoding

import pandas as pd

# Create Dataset
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
})

# Add Gender Column
df["Gender"] = ["F", "M", "M"]

print("Original Dataset")
print(df)

# One-Hot Encoding
df_encoded = pd.get_dummies(df, columns=["Gender"])

print("\nDataset After One-Hot Encoding")
print(df_encoded)