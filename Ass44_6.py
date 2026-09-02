# Q6. Sort DataFrame by Total Marks (Descending)

import pandas as pd

# Create Dataset
data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

# Add Total Column
df["Total"] = df["Math"] + df["Science"] + df["English"]

print("Original DataFrame")
print(df)

# Sort by Total (Highest to Lowest)
df_sorted = df.sort_values(by="Total", ascending=False)

print("\nSorted DataFrame")
print(df_sorted)