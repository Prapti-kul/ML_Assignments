# Q19. Rename Math column to Mathematics

import pandas as pd

# Create Dataset
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
}

df = pd.DataFrame(data)

print("Original Columns")
print(df.columns)

# Rename Column
df.rename(columns={"Math": "Mathematics"}, inplace=True)

print("\nUpdated DataFrame")
print(df.head())