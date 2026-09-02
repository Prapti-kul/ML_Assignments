# Q8. Plot Histogram of Math Marks

import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "Math": [85, 70, 90]
})

# Histogram
plt.hist(df["Math"], bins=5, edgecolor="black")

plt.title("Distribution of Math Marks")
plt.xlabel("Math Marks")
plt.ylabel("Frequency")
plt.grid(True)

plt.show()