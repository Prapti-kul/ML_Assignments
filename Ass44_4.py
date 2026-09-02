# Q4. Display students with Science marks greater than 85

import pandas as pd

# Create Dataset
data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80],
    "English": [75, 85, 82]
}

df = pd.DataFrame(data)

# Filter Students
result = df[df["Science"] > 85]

print("Students Scoring More Than 85 in Science")
print(result)