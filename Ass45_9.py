# Q9. Rename Math column to Mathematics

import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
})

# Rename Column
df.rename(columns={"Math": "Mathematics"}, inplace=True)

print(df.head())