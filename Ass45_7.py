# Q7. Export DataFrame to CSV

import pandas as pd

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
})

# Calculate Total and Status
df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Status"] = df["Total"].apply(lambda x: "Pass" if x >= 250 else "Fail")

# Export to CSV
df.to_csv("students_result.csv", index=False)

print("CSV File Saved Successfully")