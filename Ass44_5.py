# Q5. Replace Charlie with Chris

import pandas as pd

# Create Dataset
data = {
    "Name": ["Charlie", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

# Replace Name
df["Name"] = df["Name"].replace("Charlie", "Chris")

print("Updated DataFrame")
print(df)