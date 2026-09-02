# Q15. Add Status column based on Total Marks

import pandas as pd

# Create Dataset
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
})

# Calculate Total Marks
df["Total"] = df["Math"] + df["Science"] + df["English"]

# Create Status Column
df["Status"] = df["Total"].apply(
    lambda x: "Pass" if x >= 250 else "Fail"
)

print("Student Result")
print(df[["Name", "Total", "Status"]])