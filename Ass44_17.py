# Q17. Export the final DataFrame to a CSV file

import pandas as pd

# Create Dataset
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90],
    "Science": [92, 75, 88],
    "English": [78, 80, 95]
}

df = pd.DataFrame(data)

# Calculate Total and Status
df["Total"] = df["Math"] + df["Science"] + df["English"]
df["Status"] = df["Total"].apply(lambda x: "Pass" if x >= 250 else "Fail")

# Export to CSV
df.to_csv("students_result.csv", index=False)

print("CSV file saved successfully.")