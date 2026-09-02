# Q9. Fill Missing Values with Mean

import pandas as pd
import numpy as np

# Create Dataset with Missing Values
data2 = {
    "Name": ["Dan", "Eve", "Frank"],
    "Math": [np.nan, 76, 88],
    "Science": [91, np.nan, 85]
}

df2 = pd.DataFrame(data2)

print("Original DataFrame")
print(df2)

# Fill Missing Values with Mean
df2.fillna(df2.mean(numeric_only=True), inplace=True)

print("\nUpdated DataFrame")
print(df2)