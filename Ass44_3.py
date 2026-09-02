# Q3. Add Total column

import pandas as pd

# Create Dataset
data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

# Add Total Marks
df["Total"] = df["Math"] + df["Science"] + df["English"]

print("Student Data with Total Marks")
print(df)